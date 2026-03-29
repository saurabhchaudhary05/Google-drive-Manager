"""
Configuration constants for Google Drive Manager.
"""

from typing import Tuple

# Google Drive API scopes
SCOPES = ['https://www.googleapis.com/auth/drive']

# Credentials & token paths
CREDENTIALS_PATH = 'credentials.json'
TOKEN_PATH = 'token.pickle'

# File type mappings: MIME type → (label, icon, color)
FILE_TYPE_MAP = {
    'application/vnd.google-apps.folder': ('Folder', '📁', '#FFB347'),
    'application/vnd.google-apps.document': ('Google Doc', '📝', '#4285F4'),
    'application/vnd.google-apps.spreadsheet': ('Google Sheet', '📊', '#0F9D58'),
    'application/vnd.google-apps.presentation': ('Google Slides', '📽️', '#F4B400'),
    'application/vnd.google-apps.form': ('Google Form', '📋', '#7B1FA2'),
    'application/pdf': ('PDF', '📕', '#DB4437'),
    'image/png': ('PNG Image', '🖼️', '#00BCD4'),
    'image/jpeg': ('JPEG Image', '🖼️', '#00BCD4'),
    'image/gif': ('GIF Image', '🖼️', '#00BCD4'),
    'image/svg+xml': ('SVG Image', '🖼️', '#00BCD4'),
    'video/mp4': ('MP4 Video', '🎬', '#FF5722'),
    'audio/mpeg': ('MP3 Audio', '🎵', '#9C27B0'),
    'application/zip': ('ZIP Archive', '📦', '#795548'),
    'text/plain': ('Text File', '📄', '#607D8B'),
    'text/csv': ('CSV File', '📈', '#009688'),
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ('Word Doc', '📘', '#2B579A'),
    'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': ('Excel Sheet', '📗', '#217346'),
    'application/vnd.openxmlformats-officedocument.presentationml.presentation': ('PowerPoint', '📙', '#D24726'),
}

FOLDER_MIME = 'application/vnd.google-apps.folder'


def get_file_info(mime_type: str) -> Tuple[str, str, str]:
    """Return (label, icon, color) for a MIME type."""
    return FILE_TYPE_MAP.get(mime_type, ('Other', '📎', '#9E9E9E'))
