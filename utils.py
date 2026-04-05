"""
Shared utility functions.
"""

import streamlit as st


def human_size(num_bytes: int) -> str:
    """Convert bytes to a human-readable string."""
    for unit in ('B', 'KB', 'MB', 'GB', 'TB'):
        if abs(num_bytes) < 1024.0:
            return f"{num_bytes:,.1f} {unit}"
        num_bytes /= 1024.0
    return f"{num_bytes:,.1f} PB"


def init_session_state():
    """Initialize Streamlit session-state defaults."""
    defaults = {
        'authenticated': False,
        'copy_history': [],
        'folder_cache': [],
        'analysis_cache': {},
        'search_results': [],
        'client_config': None,      # uploaded OAuth client JSON
        'oauth_flow': None,         # in-progress Flow object
        'auth_url': None,           # URL for user to visit
        'user_creds': None,         # serialized Credentials dict
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v
