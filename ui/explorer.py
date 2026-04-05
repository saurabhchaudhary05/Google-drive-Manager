"""
Explorer tab — file search and folder browser with filtering.
"""

import streamlit as st

from config import get_file_info
from drive_manager import GoogleDriveManager


def render_explorer(mgr: GoogleDriveManager):
    st.markdown("## 🗂️ Folder Explorer")

    if not st.session_state.get('authenticated'):
        st.markdown("""
        <div class="welcome-card">
            <span class="welcome-icon">🗂️</span>
            <div class="welcome-title">Folder Explorer</div>
            <div class="welcome-desc">Authenticate via the sidebar to search files and browse your Drive folders.</div>
        </div>
        """, unsafe_allow_html=True)
        return

    if not mgr.service:
        st.error("Could not connect.")
        return

    # Search
    col_search, col_btn = st.columns([4, 1])
    with col_search:
        search_q = st.text_input("🔍 Search files by name",
                                 placeholder="e.g. project report…")
    with col_btn:
        st.write("")
        st.write("")
        search_go = st.button("Search", use_container_width=True)

    if search_go and search_q:
        with st.spinner("Searching…"):
            results = mgr.search_files(search_q)
            st.session_state['search_results'] = results

    if st.session_state.get('search_results'):
        results = st.session_state['search_results']
        st.markdown(f"""
        <div style="margin:0.5rem 0 1rem;">
            <span class="badge badge-success">Found {len(results)} results</span>
        </div>
        """, unsafe_allow_html=True)
        for f in results:
            label, icon, _ = get_file_info(f.get('mimeType', ''))
            st.markdown(f"""
            <div class="file-row">
                <span class="file-icon">{icon}</span>
                <span class="file-name">{f['name']}</span>
                <span class="file-meta">{label}</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")

    # Folder browser
    st.markdown("### 📂 My Folders")
    if st.button("🔄 Load Folders", use_container_width=False):
        with st.spinner("Loading…"):
            folders = mgr.list_my_folders(100)
            st.session_state['folder_cache'] = folders

    folders = st.session_state.get('folder_cache', [])
    if folders:
        filter_text = st.text_input("Filter folders…",
                                    placeholder="Type to filter")
        filtered = [f for f in folders
                    if filter_text.lower() in f['name'].lower()] \
            if filter_text else folders

        st.markdown(f"""
        <div style="margin:0.5rem 0 1rem;">
            <span class="badge badge-info">Showing {len(filtered)} of {len(folders)} folders</span>
        </div>
        """, unsafe_allow_html=True)

        for folder in filtered:
            mod = folder.get('modifiedTime', '')[:10]
            fid = folder['id']
            short_id = fid[:18] + '…' if len(fid) > 18 else fid
            st.markdown(f"""
            <div class="folder-card">
                <span style="font-size:1.3rem;">📁</span>
                <span class="folder-name">{folder['name']}</span>
                <span class="folder-id">{short_id}</span>
                <span class="folder-date">{mod}</span>
            </div>
            """, unsafe_allow_html=True)
    elif not st.session_state.get('folder_cache'):
        st.markdown("""
        <div class="empty-state">
            <span class="empty-icon">📂</span>
            <div class="empty-text">Click "Load Folders" to browse your Drive</div>
        </div>
        """, unsafe_allow_html=True)
