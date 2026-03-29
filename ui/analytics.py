"""
Analytics tab — deep folder scanning, charts, and tree view.
"""

import os
from typing import List, Dict

import streamlit as st
import plotly.express as px
import pandas as pd

from config import TOKEN_PATH, FOLDER_MIME, get_file_info
from drive_manager import GoogleDriveManager
from utils import human_size


def render_analytics(mgr: GoogleDriveManager):
    st.markdown("## 📈 Folder Analytics")

    if not os.path.exists(TOKEN_PATH):
        st.info("Authenticate via the sidebar first.")
        return

    if not mgr.service and not mgr.authenticate():
        st.error("Could not connect.")
        return

    folder_id = st.text_input("Enter Folder ID to analyze",
                              placeholder="Paste a Google Drive folder ID")
    depth = st.slider("Scan depth", 1, 5, 3)

    if st.button("🔬 Analyze Folder", type="primary"):
        if not folder_id:
            st.warning("Please enter a folder ID.")
            return
        with st.spinner("Scanning folder structure… this may take a moment."):
            stats = mgr.analyze_folder_deep(folder_id, max_depth=depth)
            st.session_state['analysis_cache'][folder_id] = stats

    stats = st.session_state.get('analysis_cache', {}).get(folder_id)
    if not stats:
        st.caption("Enter a folder ID and click Analyze to see insights.")
        return

    # KPI row
    c1, c2, c3 = st.columns(3)
    for col, val, label in [
        (c1, str(stats['total_files']), 'Files'),
        (c2, str(stats['total_folders']), 'Subfolders'),
        (c3, human_size(stats['total_size']), 'Total Size'),
    ]:
        col.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{val}</div>
            <div class="metric-label">{label}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Charts
    type_counts = stats.get('type_counts', {})
    if type_counts:
        col_left, col_right = st.columns(2)

        with col_left:
            df = pd.DataFrame(
                list(type_counts.items()), columns=['Type', 'Count']
            ).sort_values('Count', ascending=True)
            fig = px.bar(df, x='Count', y='Type', orientation='h',
                         color='Count',
                         color_continuous_scale=['#3F3D8F', '#6C63FF', '#8B83FF'],
                         title='File Type Distribution')
            fig.update_layout(
                height=350, paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)', font={'color': 'white'},
                showlegend=False, coloraxis_showscale=False,
            )
            st.plotly_chart(fig, use_container_width=True)

        with col_right:
            fig2 = px.pie(df, names='Type', values='Count', hole=0.45,
                          title='Composition',
                          color_discrete_sequence=px.colors.sequential.Purples_r)
            fig2.update_layout(
                height=350, paper_bgcolor='rgba(0,0,0,0)',
                font={'color': 'white'},
            )
            st.plotly_chart(fig2, use_container_width=True)

    # File tree
    st.markdown("### 🌲 Folder Tree")
    _render_tree(stats.get('items', []), 0)


def _render_tree(items: List[Dict], depth: int):
    """Render a visual file tree."""
    for item in items:
        indent = "│&nbsp;&nbsp;&nbsp;" * depth
        prefix = "├── " if depth > 0 else ""
        size_str = human_size(item['size']) if item['size'] else ''
        extra = (
            f" ({item.get('child_count', 0)} items)"
            if item['mime'] == FOLDER_MIME
            else f" — {size_str}" if size_str else ''
        )
        st.markdown(
            f"`{indent}{prefix}`{item['icon']} **{item['name']}**"
            f"<span style='opacity:0.5;font-size:0.8rem'>{extra}</span>",
            unsafe_allow_html=True,
        )
        if 'children' in item:
            _render_tree(item['children'], depth + 1)
