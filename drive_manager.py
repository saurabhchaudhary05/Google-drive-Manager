"""
Google Drive API backend — authentication, queries, analytics, and copy operations.
"""

import json
import logging
import time
from typing import Optional, List, Dict, Tuple
from collections import Counter

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from config import SCOPES, FOLDER_MIME, get_file_info

logger = logging.getLogger(__name__)


def _get_redirect_uri(client_config: dict) -> str:
    """Pick the correct redirect URI from the client config."""
    # Desktop app ("installed") — use http://localhost
    if "installed" in client_config:
        uris = client_config["installed"].get("redirect_uris", [])
        # Prefer http://localhost if listed, otherwise first URI
        for u in uris:
            if "localhost" in u:
                return u
        return uris[0] if uris else "http://localhost"
    # Web app ("web") — use the first registered redirect URI
    if "web" in client_config:
        uris = client_config["web"].get("redirect_uris", [])
        return uris[0] if uris else "http://localhost"
    return "http://localhost"


class GoogleDriveManager:
    """Full-featured Google Drive manager with analytics capabilities."""

    def __init__(self):
        self.service = None
        self.creds = None

    # ── Session-based authentication (scalable, multi-user) ─────────────

    @staticmethod
    def build_auth_url(client_config: dict) -> Tuple[Flow, str]:
        """Build an OAuth authorization URL from an uploaded client config.
        Returns (flow, auth_url).
        """
        redirect_uri = _get_redirect_uri(client_config)
        flow = Flow.from_client_config(client_config, scopes=SCOPES,
                                       redirect_uri=redirect_uri)
        auth_url, _ = flow.authorization_url(prompt="consent",
                                             access_type="offline")
        return flow, auth_url

    @staticmethod
    def exchange_code(flow: Flow, code: str) -> Credentials:
        """Exchange the authorization code for credentials."""
        flow.fetch_token(code=code)
        return flow.credentials

    @staticmethod
    def creds_to_dict(creds: Credentials) -> dict:
        """Serialize credentials to a JSON-safe dict for session storage."""
        return {
            "token": creds.token,
            "refresh_token": creds.refresh_token,
            "token_uri": creds.token_uri,
            "client_id": creds.client_id,
            "client_secret": creds.client_secret,
            "scopes": list(creds.scopes or []),
        }

    @staticmethod
    def creds_from_dict(data: dict) -> Credentials:
        """Deserialize credentials stored in session state."""
        return Credentials(
            token=data["token"],
            refresh_token=data.get("refresh_token"),
            token_uri=data["token_uri"],
            client_id=data["client_id"],
            client_secret=data["client_secret"],
            scopes=data.get("scopes"),
        )

    def authenticate_from_session(self, creds_dict: dict) -> bool:
        """Authenticate using credentials stored in Streamlit session state."""
        try:
            self.creds = self.creds_from_dict(creds_dict)
            if not self.creds.valid:
                if self.creds.expired and self.creds.refresh_token:
                    self.creds.refresh(Request())
                else:
                    logger.error("Session credentials invalid and cannot refresh")
                    return False
            self.service = build('drive', 'v3', credentials=self.creds)
            logger.info("Session authentication successful")
            return True
        except Exception as e:
            logger.error(f"Session authentication error: {e}")
            return False

    def authenticate(self) -> bool:
        """Re-use already-loaded creds (set by authenticate_from_session)."""
        if self.service:
            return True
        if self.creds and self.creds.valid:
            self.service = build('drive', 'v3', credentials=self.creds)
            return True
        return False

    # ── Drive information ───────────────────────────────────────────────
    def get_storage_info(self) -> Optional[Dict]:
        try:
            return self.service.about().get(
                fields='storageQuota, user'
            ).execute()
        except Exception as e:
            logger.error(f"get_storage_info error: {e}")
            return None

    def get_recent_files(self, count: int = 20) -> List[Dict]:
        try:
            results = self.service.files().list(
                pageSize=count,
                orderBy='modifiedTime desc',
                fields='files(id, name, mimeType, modifiedTime, size, owners)',
                q='trashed=false'
            ).execute()
            return results.get('files', [])
        except Exception as e:
            logger.error(f"get_recent_files error: {e}")
            return []

    def search_files(self, query: str, max_results: int = 50) -> List[Dict]:
        try:
            results = self.service.files().list(
                q=f"name contains '{query}' and trashed=false",
                pageSize=max_results,
                fields='files(id, name, mimeType, modifiedTime, size)',
                orderBy='modifiedTime desc'
            ).execute()
            return results.get('files', [])
        except HttpError:
            return []

    # ── Folder operations ───────────────────────────────────────────────
    def get_folder_by_id(self, folder_id: str) -> Optional[Dict]:
        try:
            folder = self.service.files().get(
                fileId=folder_id,
                fields='id, name, mimeType, modifiedTime, owners'
            ).execute()
            if folder.get('mimeType') != FOLDER_MIME:
                logger.error(f"{folder_id} is not a folder")
                return None
            return folder
        except HttpError as e:
            logger.error(f"Error getting folder: {e}")
            return None

    def create_folder(self, folder_name: str, parent_id: str) -> Optional[Dict]:
        try:
            metadata = {
                'name': folder_name,
                'mimeType': FOLDER_MIME,
                'parents': [parent_id]
            }
            folder = self.service.files().create(
                body=metadata, fields='id, name'
            ).execute()
            logger.info(f"Created folder: {folder_name}")
            return folder
        except HttpError as e:
            logger.error(f"Error creating folder: {e}")
            return None

    def list_folder_contents(self, folder_id: str,
                             include_size: bool = False) -> List[Dict]:
        try:
            items, page_token = [], None
            fields = 'nextPageToken, files(id, name, mimeType, modifiedTime'
            if include_size:
                fields += ', size'
            fields += ')'
            while True:
                results = self.service.files().list(
                    q=f"'{folder_id}' in parents and trashed=false",
                    fields=fields, pageSize=100, pageToken=page_token
                ).execute()
                items.extend(results.get('files', []))
                page_token = results.get('nextPageToken')
                if not page_token:
                    break
            return items
        except HttpError as e:
            logger.error(f"Error listing contents: {e}")
            return []

    def list_my_folders(self, max_results: int = 100) -> List[Dict]:
        try:
            if not self.service:
                self.authenticate()
            results = self.service.files().list(
                q=f"mimeType='{FOLDER_MIME}' and trashed=false",
                fields='files(id, name, modifiedTime)',
                pageSize=max_results,
                orderBy='modifiedTime desc'
            ).execute()
            return results.get('files', [])
        except Exception as e:
            logger.error(f"Error listing folders: {e}")
            return []

    # ── Deep analytics ──────────────────────────────────────────────────
    def analyze_folder_deep(self, folder_id: str,
                            depth: int = 0, max_depth: int = 5) -> Dict:
        stats: Dict = {
            'total_files': 0,
            'total_folders': 0,
            'total_size': 0,
            'type_counts': Counter(),
            'items': [],
            'depth': depth,
        }
        if depth > max_depth:
            return stats
        items = self.list_folder_contents(folder_id, include_size=True)
        for item in items:
            mime = item.get('mimeType', '')
            label, icon, _ = get_file_info(mime)
            item_info = {
                'name': item['name'],
                'id': item['id'],
                'type': label,
                'icon': icon,
                'mime': mime,
                'depth': depth,
                'size': int(item.get('size', 0)),
                'modified': item.get('modifiedTime', ''),
            }
            if mime == FOLDER_MIME:
                stats['total_folders'] += 1
                sub = self.analyze_folder_deep(item['id'], depth + 1, max_depth)
                stats['total_files'] += sub['total_files']
                stats['total_folders'] += sub['total_folders']
                stats['total_size'] += sub['total_size']
                stats['type_counts'] += sub['type_counts']
                item_info['children'] = sub['items']
                item_info['child_count'] = sub['total_files'] + sub['total_folders']
            else:
                stats['total_files'] += 1
                stats['total_size'] += int(item.get('size', 0))
                stats['type_counts'][label] += 1
            stats['items'].append(item_info)
        return stats

    # ── Copy operations ─────────────────────────────────────────────────
    def copy_file(self, file_id: str, file_name: str,
                  dest_folder_id: str) -> bool:
        try:
            self.service.files().copy(
                fileId=file_id,
                body={'name': file_name, 'parents': [dest_folder_id]},
                fields='id, name'
            ).execute()
            logger.info(f"Copied: {file_name}")
            return True
        except HttpError as e:
            logger.error(f"Error copying {file_name}: {e}")
            return False

    def copy_folder_recursive(self, source_id: str, dest_parent_id: str,
                              folder_name: str,
                              progress_callback=None,
                              stats: Optional[Dict] = None) -> bool:
        try:
            new_folder = self.create_folder(folder_name, dest_parent_id)
            if not new_folder:
                return False
            nid = new_folder['id']
            items = self.list_folder_contents(source_id)
            if not items:
                return True
            total = len(items)
            for idx, item in enumerate(items, 1):
                if progress_callback:
                    progress_callback(idx, total, item['name'])
                if stats is not None:
                    stats['processed'] = stats.get('processed', 0) + 1
                if item['mimeType'] == FOLDER_MIME:
                    self.copy_folder_recursive(
                        item['id'], nid, item['name'],
                        progress_callback, stats
                    )
                else:
                    self.copy_file(item['id'], item['name'], nid)
            return True
        except Exception as e:
            logger.error(f"Recursive error: {e}")
            return False

    def copy_folder(self, source_id: str, dest_id: str,
                    new_name: Optional[str] = None,
                    progress_callback=None) -> Tuple[bool, Dict]:
        stats: Dict = {'processed': 0, 'start': time.time()}
        try:
            if not self.authenticate():
                return False, stats
            source = self.get_folder_by_id(source_id)
            if not source:
                return False, stats
            dest = self.get_folder_by_id(dest_id)
            if not dest:
                return False, stats
            folder_name = new_name or source['name']
            success = self.copy_folder_recursive(
                source_id, dest_id, folder_name,
                progress_callback, stats
            )
            stats['duration'] = round(time.time() - stats['start'], 1)
            stats['source_name'] = source['name']
            stats['dest_name'] = dest['name']
            return success, stats
        except Exception as e:
            logger.error(f"Error: {e}")
            stats['duration'] = round(time.time() - stats['start'], 1)
            return False, stats
