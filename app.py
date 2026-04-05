"""
Google Drive Manager — Entry Point
Run with:  streamlit run app.py
"""

import streamlit as st

from styles import CUSTOM_CSS
from utils import init_session_state
from drive_manager import GoogleDriveManager

from ui.sidebar import render_sidebar
from ui.dashboard import render_dashboard
from ui.explorer import render_explorer
from ui.analytics import render_analytics
from ui.copy_tool import render_copy_tool
from ui.help_page import render_help


def main():
    st.set_page_config(
        page_title="Google Drive Manager",
        page_icon="☁️",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    init_session_state()

    mgr = GoogleDriveManager()

    # Restore session-based credentials if available
    if st.session_state.get('user_creds'):
        mgr.authenticate_from_session(st.session_state['user_creds'])
        # Persist any refreshed token back to session
        st.session_state['user_creds'] = GoogleDriveManager.creds_to_dict(mgr.creds)

    # Hero banner
    st.markdown("""
    <div class="hero-banner">
        <p class="hero-title">☁️ Google Drive Manager</p>
        <p class="hero-sub">
            Explore, analyze, and copy your Google Drive folders with
            real-time analytics and one-click operations.
        </p>
    </div>
    """, unsafe_allow_html=True)

    render_sidebar()

    # Show a welcome state or the main tabs
    if not st.session_state.get('authenticated'):
        st.markdown("""
        <div class="welcome-card">
            <span class="welcome-icon">🔐</span>
            <div class="welcome-title">Get Started</div>
            <div class="welcome-desc">
                Upload your OAuth credentials in the sidebar to connect your Google Drive.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("")

        c1, c2, c3, c4 = st.columns(4)
        features = [
            ("📊", "Dashboard", "Storage stats and recent files"),
            ("🗂️", "Explorer", "Search and browse folders"),
            ("📈", "Analytics", "Charts and file-type breakdown"),
            ("🚀", "Copy Tool", "Recursive copy with progress"),
        ]
        for col, (icon, title, desc) in zip([c1, c2, c3, c4], features):
            col.markdown(f"""
            <div class="feature-card">
                <span class="feature-icon">{icon}</span>
                <div class="feature-title">{title}</div>
                <div class="feature-desc">{desc}</div>
            </div>
            """, unsafe_allow_html=True)
    else:
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📊 Dashboard",
            "🗂️ Explorer",
            "📈 Analytics",
            "🚀 Copy Tool",
            "💡 Help",
        ])

        with tab1:
            render_dashboard(mgr)
        with tab2:
            render_explorer(mgr)
        with tab3:
            render_analytics(mgr)
        with tab4:
            render_copy_tool(mgr)
        with tab5:
            render_help()

    # Footer
    st.markdown("""
    <div class="app-footer">
        <span class="tech-badge">Python</span>
        <span class="tech-badge">Streamlit</span>
        <span class="tech-badge">Google Drive API</span>
        <span class="tech-badge">Plotly</span>
        <span class="tech-badge">OAuth 2.0</span>
        <br><br>
        Google Drive Manager v2.0 — Built with ❤️
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
