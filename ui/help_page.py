"""
Help tab — features, security info, architecture, troubleshooting.
"""

import streamlit as st


def render_help():
    st.markdown("## 💡 Help & Information")

    # Feature cards in a grid
    st.markdown("### ✨ Features")
    c1, c2, c3 = st.columns(3)
    features = [
        ("📊", "Live Dashboard", "Storage stats and recent files"),
        ("🔍", "File Search", "Search your entire Drive instantly"),
        ("📈", "Folder Analytics", "Charts and visual file trees"),
        ("🗂️", "Folder Explorer", "Browse and filter your folders"),
        ("🚀", "Recursive Copy", "Copy folders with live progress"),
        ("🔐", "Self-Service Auth", "Upload credentials — no config needed"),
    ]
    for i, (icon, title, desc) in enumerate(features):
        col = [c1, c2, c3][i % 3]
        col.markdown(f"""
        <div class="feature-card">
            <span class="feature-icon">{icon}</span>
            <div class="feature-title">{title}</div>
            <div class="feature-desc">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown("### 🔒 Privacy & Security")
        st.markdown("""
        <div class="glass-panel">
            <ul>
                <li>OAuth 2.0 authentication (industry standard)</li>
                <li>Credentials stay in your browser session only</li>
                <li>No data sent to third-party servers</li>
                <li>You control all permissions</li>
                <li>Revoke access anytime from Google settings</li>
                <li>Tokens auto-refresh and never persisted on disk</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col_right:
        st.markdown("### 🏗️ Architecture")
        st.markdown("""
        <div class="arch-layer" style="animation-delay:0s;">
            <div class="arch-title">Streamlit Frontend</div>
            <div class="arch-sub">Dashboard · Explorer · Analytics · Copy Tool</div>
        </div>
        <div class="arch-connector">▼</div>
        <div class="arch-layer" style="animation-delay:0.1s;">
            <div class="arch-title">GoogleDriveManager</div>
            <div class="arch-sub">Auth · Storage · Search · Analyze · Copy</div>
        </div>
        <div class="arch-connector">▼</div>
        <div class="arch-layer" style="animation-delay:0.2s;">
            <div class="arch-title">Google Drive API v3</div>
            <div class="arch-sub">REST API · OAuth 2.0</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### 🛠️ Tech Stack")
    techs = [
        "Python 3.10+", "Streamlit", "Google Drive API v3",
        "Plotly", "Pandas", "OAuth 2.0",
    ]
    badges_html = " ".join(
        f'<span class="tech-badge">{t}</span>' for t in techs
    )
    st.markdown(badges_html, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### 🐛 Troubleshooting")
    with st.expander("Authentication not working"):
        st.markdown(
            "Click **Disconnect** in the sidebar, re-upload your credentials, "
            "and generate a new authorization link. Make sure you grant all "
            "requested permissions."
        )
    with st.expander("Invalid credentials file"):
        st.markdown(
            "The uploaded JSON must contain an `installed` or `web` key. "
            "Download a fresh OAuth client ID from Google Cloud Console → "
            "APIs & Services → Credentials → Desktop App."
        )
    with st.expander("Invalid folder ID"):
        st.markdown(
            "Copy the ID after `/folders/` in the Drive URL. "
            "Use the Explorer tab to browse and find folder IDs."
        )
