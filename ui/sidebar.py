"""
Sidebar component — self-service auth, status, setup guide, and activity timeline.
"""

import json
import streamlit as st

from drive_manager import GoogleDriveManager
from config import get_file_info


def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style="text-align:center; margin-bottom:1rem; padding:0.8rem; border:2px solid rgba(162,155,254,0.35); border-radius:12px; background:rgba(255,255,255,0.08);">
            <span style="font-size:1.5rem;">☁️</span>
            <div style="font-weight:700; font-size:0.95rem; margin-top:0.2rem; color:#E6E8F0;">Drive Manager</div>
            <div style="font-size:0.68rem; color:#8B8FA3;">v2.0</div>
        </div>
        """, unsafe_allow_html=True)

        # ── Connected state ──────────────────────────────────────────────
        if st.session_state.get('authenticated'):
            st.markdown("""
            <div class="step-container" style="text-align:center; padding:0.8rem;">
                <span style="font-size:1.3rem;">✅</span>
                <div style="font-weight:700; font-size:0.88rem; margin:0.3rem 0 0.2rem; color:#FFFFFF;">Connected</div>
                <span class="badge badge-success">● Google Drive Active</span>
            </div>
            """, unsafe_allow_html=True)
            if st.button("🔓 Disconnect / Switch Account",
                         use_container_width=True):
                st.session_state['authenticated'] = False
                st.session_state['user_creds'] = None
                st.session_state['oauth_flow'] = None
                st.session_state['auth_url'] = None
                st.rerun()

        # ── Not connected ───────────────────────────────────────────────
        else:
            st.markdown("""
            <div class="step-container" style="text-align:center; padding:0.8rem;">
                <span style="font-size:1.3rem;">🔒</span>
                <div style="font-weight:700; font-size:0.88rem; margin:0.3rem 0 0.2rem; color:#FFFFFF;">Not Connected</div>
                <span class="badge badge-warning">● Authenticate to continue</span>
            </div>
            """, unsafe_allow_html=True)

            # Step 1 — Upload credentials JSON
            has_config = st.session_state.get('client_config') is not None
            step1_num_cls = "step-number done" if has_config else "step-number"
            st.markdown(f"""
            <div class="step-header">
                <span class="{step1_num_cls}">{"✓" if has_config else "1"}</span>
                <span class="step-title">Upload OAuth Credentials</span>
            </div>
            """, unsafe_allow_html=True)

            uploaded = st.file_uploader(
                "Upload credentials.json",
                type=["json"],
                help="Download from Google Cloud Console → APIs & Services → Credentials",
                label_visibility="collapsed",
            )
            if uploaded is not None:
                try:
                    client_config = json.loads(uploaded.getvalue())
                    if "installed" not in client_config and "web" not in client_config:
                        st.error("Invalid file — must contain 'installed' or 'web' key.")
                    else:
                        st.session_state['client_config'] = client_config
                        st.success("✓ Credentials loaded")
                except json.JSONDecodeError:
                    st.error("File is not valid JSON.")

            # Step 2 — Generate auth URL
            if st.session_state.get('client_config') and not st.session_state.get('auth_url'):
                st.markdown("""
                <div class="step-header" style="margin-top:1rem;">
                    <span class="step-number">2</span>
                    <span class="step-title">Authorize with Google</span>
                </div>
                """, unsafe_allow_html=True)
                if st.button("🔐 Generate Authorization Link",
                             type="primary", use_container_width=True):
                    flow, auth_url = GoogleDriveManager.build_auth_url(
                        st.session_state['client_config']
                    )
                    st.session_state['oauth_flow'] = flow
                    st.session_state['auth_url'] = auth_url
                    st.rerun()

            # Step 3 — Show URL + accept code
            if st.session_state.get('auth_url'):
                st.markdown("""
                <div class="step-header" style="margin-top:1rem;">
                    <span class="step-number">2</span>
                    <span class="step-title">Authorize with Google</span>
                </div>
                """, unsafe_allow_html=True)
                st.info("Open the link below, sign in, then **copy the `code` value from the URL bar** after you're redirected. "
                        "The page won't load — that's expected. Just copy from the URL.")
                st.code(st.session_state['auth_url'], language=None)

                st.markdown("""
                <div class="step-header" style="margin-top:1rem;">
                    <span class="step-number">3</span>
                    <span class="step-title">Paste the Code from URL</span>
                </div>
                """, unsafe_allow_html=True)

                st.caption("After sign-in the browser will redirect to `http://localhost?code=XXXX&scope=...` — "
                           "copy everything after `code=` and before `&`.")

                auth_code = st.text_input("Authorization code",
                                          type="password",
                                          label_visibility="collapsed",
                                          placeholder="Paste authorization code here…")

                if st.button("✅ Connect", type="primary",
                             use_container_width=True):
                    if not auth_code.strip():
                        st.error("Please paste the authorization code.")
                    else:
                        try:
                            flow = st.session_state['oauth_flow']
                            creds = GoogleDriveManager.exchange_code(
                                flow, auth_code.strip()
                            )
                            creds_dict = GoogleDriveManager.creds_to_dict(creds)
                            mgr = GoogleDriveManager()
                            if mgr.authenticate_from_session(creds_dict):
                                st.session_state['user_creds'] = \
                                    GoogleDriveManager.creds_to_dict(mgr.creds)
                                st.session_state['authenticated'] = True
                                st.session_state['oauth_flow'] = None
                                st.session_state['auth_url'] = None
                                st.rerun()
                            else:
                                st.error("Authentication failed — try again.")
                        except Exception as exc:
                            st.error(f"Error: {exc}")

        st.markdown("---")

        # ── Setup guide ─────────────────────────────────────────────────
        with st.expander("📖 Setup Guide"):
            st.markdown("""
**1. Enable Google Drive API**
- Go to [Google Cloud Console](https://console.cloud.google.com/)
- Create / select a project → Enable **Google Drive API**

**2. Create OAuth Credentials**
- APIs & Services → Credentials
- \+ Create Credentials → OAuth client ID
- Choose **Desktop app** → Download JSON

**3. Upload & Authenticate**
- Upload the JSON in the sidebar above
- Click **Generate Authorization Link**
- Sign in and paste the code back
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

        # ── Activity timeline ────────────────────────────────────────────
        st.markdown("### 📜 Recent Activity")

        if st.session_state.get('authenticated'):
            # Show real Drive activity
            try:
                mgr = GoogleDriveManager()
                mgr.authenticate_from_session(st.session_state['user_creds'])
                recent = mgr.get_recent_files(8)
                if recent:
                    for f in recent:
                        _, icon, _ = get_file_info(f.get('mimeType', ''))
                        mod = f.get('modifiedTime', '')
                        # Format: "2024-03-15T10:30:00Z" → "Mar 15, 10:30"
                        display_time = mod[:10] if mod else ''
                        if len(mod) >= 16:
                            display_time = mod[5:10] + ' · ' + mod[11:16]
                        st.markdown(f"""
                        <div class="timeline-item">
                            <div class="timeline-time">{display_time}</div>
                            <div class="timeline-title">{icon} {f['name'][:35]}{'…' if len(f.get('name',''))>35 else ''}</div>
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class="empty-state">
                        <span class="empty-icon">📂</span>
                        <div class="empty-text">No recent files</div>
                    </div>
                    """, unsafe_allow_html=True)
            except Exception:
                st.markdown("""
                <div class="empty-state">
                    <span class="empty-icon">⚠️</span>
                    <div class="empty-text">Could not load activity</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="empty-state">
                <span class="empty-icon">📭</span>
                <div class="empty-text">Connect to see activity</div>
            </div>
            """, unsafe_allow_html=True)

        # Copy operation history
        history = st.session_state.get('copy_history', [])
        if history:
            st.markdown("### 📝 Copy History")
            for entry in reversed(history[-5:]):
                st.markdown(f"""
                <div class="timeline-item">
                    <div class="timeline-time">{entry['time']}</div>
                    <div class="timeline-title">{entry['title']}</div>
                    <div style="font-size:0.8rem;opacity:0.5;">
                        {entry['detail']}
                    </div>
                </div>
                """, unsafe_allow_html=True)
