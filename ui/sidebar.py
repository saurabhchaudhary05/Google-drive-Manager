"""
Sidebar component — auth status, setup guide, and activity timeline.
"""

import os
import streamlit as st

from config import CREDENTIALS_PATH, TOKEN_PATH
from drive_manager import GoogleDriveManager


def render_sidebar():
    with st.sidebar:
        st.markdown("### ⚡ Quick Status")

        # Auth status
        is_auth = os.path.exists(TOKEN_PATH)
        if is_auth:
            st.markdown(
                '<span class="badge badge-success">● Connected</span>',
                unsafe_allow_html=True,
            )
            if st.button("🔄 Re-authenticate", use_container_width=True):
                os.remove(TOKEN_PATH)
                st.session_state['authenticated'] = False
                st.rerun()
        else:
            st.markdown(
                '<span class="badge badge-warning">● Not connected</span>',
                unsafe_allow_html=True,
            )
            if st.button("🔐 Authenticate Now", type="primary",
                         use_container_width=True):
                mgr = GoogleDriveManager()
                if mgr.authenticate():
                    st.session_state['authenticated'] = True
                    st.rerun()
                else:
                    st.error("Authentication failed")

        # Credentials check
        cred_ok = os.path.exists(CREDENTIALS_PATH)
        st.markdown(
            f'<span class="badge {"badge-success" if cred_ok else "badge-danger"}">'
            f'{"● credentials.json found" if cred_ok else "● credentials.json missing"}'
            f'</span>',
            unsafe_allow_html=True,
        )

        st.markdown("---")

        # Setup guide
        with st.expander("📖 Setup Guide"):
            st.markdown("""
**1. Enable Google Drive API**
- Go to [Google Cloud Console](https://console.cloud.google.com/)
- Create / select a project
- Enable **Google Drive API**

**2. Create OAuth Credentials**
- APIs & Services → Credentials
- \+ Create Credentials → OAuth client ID
- Choose Desktop app → Download JSON
- Rename to `credentials.json` and place here

**3. Authenticate**
- Click **Authenticate Now** above
- Browser opens for Google login
- Grant permissions — done!
            """)

        with st.expander("❓ How to find Folder IDs"):
            st.markdown("""
Open a folder in Google Drive. The URL looks like:
```
drive.google.com/drive/folders/FOLDER_ID
```
Copy everything after `/folders/`.
            """)

        st.markdown("---")

        # Copy history timeline
        st.markdown("### 📜 Recent Activity")
        history = st.session_state.get('copy_history', [])
        if history:
            for entry in reversed(history[-5:]):
                st.markdown(f"""
                <div class="timeline-item">
                    <div class="timeline-time">{entry['time']}</div>
                    <div class="timeline-title">{entry['title']}</div>
                    <div style="font-size:0.8rem;opacity:0.6">
                        {entry['detail']}
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.caption("No activity yet")
