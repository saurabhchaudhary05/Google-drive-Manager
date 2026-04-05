"""
Copy Tool tab — recursive folder copy with progress and history.
"""

from io import StringIO
from datetime import datetime

import streamlit as st

from drive_manager import GoogleDriveManager

# Shared log buffer for copy operations
log_buffer = StringIO()


def render_copy_tool(mgr: GoogleDriveManager):
    st.markdown("## 🚀 Copy Folder")

    if not st.session_state.get('authenticated'):
        st.markdown("""
        <div class="welcome-card">
            <span class="welcome-icon">🚀</span>
            <div class="welcome-title">Copy Tool</div>
            <div class="welcome-desc">Authenticate via the sidebar to copy entire Drive folders recursively.</div>
        </div>
        """, unsafe_allow_html=True)
        return

    st.markdown("""
    <div class="glass-panel">
        <h4>📋 Recursive Folder Copy</h4>
        Copy an entire Google Drive folder — including all subfolders and
        files — to another location in your Drive. Supports Google Docs,
        Sheets, Slides, and any uploaded file types.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="copy-input-card">
            <h4>📤 Source Folder</h4>
        </div>
        """, unsafe_allow_html=True)
        source_id = st.text_input(
            "Source Folder ID",
            placeholder="Paste the folder ID you want to copy",
            key="copy_source",
            label_visibility="collapsed",
        )
    with col2:
        st.markdown("""
        <div class="copy-input-card">
            <h4>📥 Destination Folder</h4>
        </div>
        """, unsafe_allow_html=True)
        dest_id = st.text_input(
            "Destination Folder ID",
            placeholder="Paste the parent folder ID to copy into",
            key="copy_dest",
            label_visibility="collapsed",
        )

    st.markdown("")
    col3, col4 = st.columns([3, 1])
    with col3:
        new_name = st.text_input(
            "New folder name (optional)",
            placeholder="Leave empty to keep original name",
            key="copy_name",
        )
    with col4:
        st.write("")
        st.write("")
        rename = st.checkbox("Rename copy", key="copy_rename")

    can_copy = bool(source_id and dest_id)

    st.markdown("")
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        go_copy = st.button(
            "🚀 Start Copy", type="primary",
            disabled=not can_copy, use_container_width=True,
        )

    if go_copy:
        log_buffer.truncate(0)
        log_buffer.seek(0)

        progress = st.progress(0, text="Initializing…")
        status_area = st.empty()

        def update(current, total, name):
            pct = current / total if total > 0 else 0
            progress.progress(pct, text=f"Copying: {name} ({current}/{total})")

        with st.spinner(""):
            final_name = new_name if rename and new_name else None
            success, stats = mgr.copy_folder(
                source_id, dest_id, final_name, update
            )

        progress.progress(1.0, text="Done!")
        logs = log_buffer.getvalue()

        if success:
            status_area.success(
                f"Copy completed! {stats.get('processed', 0)} items "
                f"in {stats.get('duration', 0)}s"
            )
            st.balloons()
            st.session_state['copy_history'].append({
                'time': datetime.now().strftime('%H:%M:%S'),
                'title': f"Copied {stats.get('source_name', 'folder')}",
                'detail': (
                    f"→ {stats.get('dest_name', 'dest')} · "
                    f"{stats.get('processed', 0)} items · "
                    f"{stats.get('duration', 0)}s"
                ),
            })
        else:
            status_area.error("Copy failed — check logs below.")

        with st.expander("📋 Operation Logs", expanded=not success):
            st.code(logs)
