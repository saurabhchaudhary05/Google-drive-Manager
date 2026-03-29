"""
Help tab — features, security info, architecture, troubleshooting.
"""

import streamlit as st


def render_help():
    st.markdown("## 💡 Help & Information")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="glass-panel">
            <h4>✨ Features</h4>
            <ul>
                <li>Interactive storage dashboard with live charts</li>
                <li>Full-text file search across your Drive</li>
                <li>Deep folder analytics & file-type breakdown</li>
                <li>Visual folder tree explorer</li>
                <li>Recursive folder copy with progress tracking</li>
                <li>Copy history & activity timeline</li>
                <li>Works with personal Google accounts</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="glass-panel">
            <h4>🔒 Privacy & Security</h4>
            <ul>
                <li>OAuth 2.0 authentication (industry standard)</li>
                <li>Credentials stored locally only</li>
                <li>No data sent to third parties</li>
                <li>You control all permissions</li>
                <li>Revoke access anytime from Google settings</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### 🏗️ Architecture")
    st.markdown("""
    ```
    ┌──────────────────────────────────────────────┐
    │               Streamlit Frontend              │
    │  Dashboard │ Explorer │ Analytics │ Copy Tool │
    ├──────────────────────────────────────────────┤
    │            GoogleDriveManager Class           │
    │  Auth · Storage · Search · Analyze · Copy     │
    ├──────────────────────────────────────────────┤
    │           Google Drive API v3 (REST)          │
    └──────────────────────────────────────────────┘
    ```
    """)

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
    with st.expander("credentials.json not found"):
        st.markdown(
            "Download OAuth credentials from Google Cloud Console, "
            "rename to `credentials.json`, place in this folder, restart."
        )
    with st.expander("Authentication not working"):
        st.markdown(
            "Delete `token.pickle`, click Re-authenticate in sidebar, "
            "grant all permissions."
        )
    with st.expander("Invalid folder ID"):
        st.markdown(
            "Copy the ID after `/folders/` in the Drive URL. "
            "Use the Explorer tab to browse your folders."
        )
