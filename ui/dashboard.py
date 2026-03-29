"""
Dashboard tab — storage KPIs, gauge chart, donut breakdown, recent files.
"""

import os
import streamlit as st
import plotly.graph_objects as go

from config import TOKEN_PATH, get_file_info
from drive_manager import GoogleDriveManager
from utils import human_size


def render_dashboard(mgr: GoogleDriveManager):
    st.markdown("## 📊 Dashboard")

    if not os.path.exists(TOKEN_PATH):
        st.info("Authenticate via the sidebar to view your Drive dashboard.")
        return

    if not mgr.service:
        if not mgr.authenticate():
            st.error("Could not connect to Google Drive.")
            return

    about = mgr.get_storage_info()
    if about:
        quota = about.get('storageQuota', {})
        user_info = about.get('user', {})
        total = int(quota.get('limit', 0))
        used = int(quota.get('usage', 0))
        drive_used = int(quota.get('usageInDrive', 0))
        trash_used = int(quota.get('usageInDriveTrash', 0))
        pct = (used / total * 100) if total else 0

        display_name = user_info.get('displayName', 'User')
        st.markdown(f"### Welcome back, **{display_name}**")

        # KPI cards
        c1, c2, c3, c4 = st.columns(4)
        for col, val, label in [
            (c1, human_size(used), 'Storage Used'),
            (c2, human_size(total - used) if total else '∞', 'Available'),
            (c3, f"{pct:.1f}%", 'Utilization'),
            (c4, human_size(trash_used), 'In Trash'),
        ]:
            col.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{val}</div>
                <div class="metric-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Charts
        col_left, col_right = st.columns([3, 2])
        with col_left:
            fig = go.Figure(go.Indicator(
                mode="gauge+number+delta",
                value=pct,
                number={'suffix': '%', 'font': {'size': 42}},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': '#6C63FF'},
                    'bgcolor': 'rgba(255,255,255,0.05)',
                    'steps': [
                        {'range': [0, 50], 'color': 'rgba(108,99,255,0.1)'},
                        {'range': [50, 80], 'color': 'rgba(255,179,0,0.1)'},
                        {'range': [80, 100], 'color': 'rgba(255,68,68,0.1)'},
                    ],
                    'threshold': {
                        'line': {'color': '#FF4444', 'width': 3},
                        'thickness': 0.8, 'value': 90
                    }
                },
                title={'text': 'Storage Utilization'}
            ))
            fig.update_layout(
                height=280, margin=dict(l=30, r=30, t=60, b=20),
                paper_bgcolor='rgba(0,0,0,0)', font={'color': 'white'}
            )
            st.plotly_chart(fig, use_container_width=True)

        with col_right:
            labels = ['Drive Files', 'Trash', 'Free']
            values = [drive_used, trash_used,
                      max(0, total - used) if total else 0]
            colors = ['#6C63FF', '#FF4444', '#2D2D44']
            fig2 = go.Figure(go.Pie(
                labels=labels, values=values,
                marker=dict(colors=colors), hole=0.55,
                textinfo='label+percent', textfont=dict(size=12)
            ))
            fig2.update_layout(
                height=280, margin=dict(l=10, r=10, t=30, b=10),
                paper_bgcolor='rgba(0,0,0,0)', font={'color': 'white'},
                showlegend=False,
                title={'text': 'Storage Breakdown', 'font': {'size': 14}}
            )
            st.plotly_chart(fig2, use_container_width=True)

    # Recent files
    st.markdown("### 🕐 Recent Files")
    recent = mgr.get_recent_files(15)
    if recent:
        for f in recent:
            label, icon, _ = get_file_info(f.get('mimeType', ''))
            mod = f.get('modifiedTime', '')[:10]
            size_str = human_size(int(f.get('size', 0))) if f.get('size') else '—'
            st.markdown(f"""
            <div class="file-row">
                <span class="file-icon">{icon}</span>
                <span class="file-name">{f['name']}</span>
                <span class="file-meta">{label} · {size_str} · {mod}</span>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.caption("No recent files found.")
