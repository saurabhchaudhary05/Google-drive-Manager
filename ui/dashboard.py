"""
Dashboard tab — storage KPIs, gauge chart, donut breakdown, recent files.
"""

import streamlit as st
import plotly.graph_objects as go

from config import get_file_info
from drive_manager import GoogleDriveManager
from utils import human_size


def render_dashboard(mgr: GoogleDriveManager):
    st.markdown("## 📊 Dashboard")

    if not st.session_state.get('authenticated'):
        st.markdown("""
        <div class="welcome-card">
            <span class="welcome-icon">📊</span>
            <div class="welcome-title">Dashboard</div>
            <div class="welcome-desc">Authenticate via the sidebar to view your Drive dashboard with storage analytics and recent files.</div>
        </div>
        """, unsafe_allow_html=True)
        return

    if not mgr.service:
        st.error("Could not connect to Google Drive.")
        return

    about = mgr.get_storage_info()
    if not about:
        st.warning("Could not retrieve storage info. Your Google Drive API may not be enabled, "
                   "or the OAuth scope was not granted. Try disconnecting and re-authenticating.")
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
                number={'suffix': '%', 'font': {'size': 36}},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': '#6C5CE7'},
                    'bgcolor': '#F0EDFF',
                    'steps': [
                        {'range': [0, 50], 'color': 'rgba(108,92,231,0.08)'},
                        {'range': [50, 80], 'color': 'rgba(243,156,18,0.12)'},
                        {'range': [80, 100], 'color': 'rgba(231,76,60,0.12)'},
                    ],
                    'threshold': {
                        'line': {'color': '#E74C3C', 'width': 3},
                        'thickness': 0.8, 'value': 90
                    }
                },
                title={'text': 'Storage Utilization', 'font': {'size': 13}}
            ))
            fig.update_layout(
                height=240, margin=dict(l=20, r=20, t=50, b=10),
                paper_bgcolor='rgba(0,0,0,0)', font={'color': '#2D3436'}
            )
            st.plotly_chart(fig, use_container_width=True)

        with col_right:
            labels = ['Drive Files', 'Trash', 'Free']
            values = [drive_used, trash_used,
                      max(0, total - used) if total else 0]
            colors = ['#6C5CE7', '#E74C3C', '#DFE6E9']
            fig2 = go.Figure(go.Pie(
                labels=labels, values=values,
                marker=dict(colors=colors, line=dict(color='#FFFFFF', width=2)),
                hole=0.55,
                textinfo='label+percent', textfont=dict(size=11)
            ))
            fig2.update_layout(
                height=240, margin=dict(l=10, r=10, t=30, b=10),
                paper_bgcolor='rgba(0,0,0,0)', font={'color': '#2D3436'},
                showlegend=False,
                title={'text': 'Storage Breakdown', 'font': {'size': 13}}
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
        st.markdown("""
        <div class="empty-state">
            <span class="empty-icon">📂</span>
            <div class="empty-text">No recent files found</div>
        </div>
        """, unsafe_allow_html=True)
