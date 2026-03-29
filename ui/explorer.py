"""
Explorer tab — file search and folder browser with filtering.
"""

import os
import streamlit as st

from config import TOKEN_PATH, get_file_info
from drive_manager import GoogleDriveManager


def render_explorer(mgr: GoogleDriveManager):
    st.markdown("## 🗂️ Folder Explorer")

    if not os.path.exists(TOKEN_PATH):
        st.info("Authenticate via the sidebar first.")
        return

    if not mgr.service and not mgr.authenticate():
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
        st.success(f"Found **{len(results)}** results")
        for f in results:
            label, icon, _ = get_file_info(f.get('mimeType', ''))
            st.markdown(f"""
            <div class="file-row">
                <span class="file-icon">{icon}</span>
                <span class="file-name">{f['name']}</span>
                <span class="file-meta">{label} · <code>{f['id'][:20]}…</code></span>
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

        st.caption(f"Showing {len(filtered)} of {len(folders)} folders")

        for folder in filtered:
            mod = folder.get('modifiedTime', '')[:10]
            c1, c2, c3 = st.columns([4, 3, 1])
            with c1:
                st.markdown(f"📁 **{folder['name']}**")
            with c2:
                st.code(folder['id'], language=None)
            with c3:
                st.caption(mod)
