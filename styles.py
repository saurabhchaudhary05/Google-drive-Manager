"""
Custom CSS theme for Google Drive Manager.
"""

CUSTOM_CSS = """
<style>
/* ── Import fonts ──────────────────────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

/* ── Keyframe animations ───────────────────────────────────────────── */
@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(12px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes fadeIn {
    from { opacity: 0; }
    to   { opacity: 1; }
}
@keyframes slideInLeft {
    from { opacity: 0; transform: translateX(-15px); }
    to   { opacity: 1; transform: translateX(0); }
}
@keyframes gradient-shift {
    0%   { background-position: 0% 50%; }
    50%  { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* ── Root variables ────────────────────────────────────────────────── */
:root {
    --accent: #6C5CE7;
    --accent-light: #A29BFE;
    --accent-dark: #5541D7;
    --success: #00B894;
    --success-bg: rgba(0,184,148,0.12);
    --warning: #F39C12;
    --warning-bg: rgba(243,156,18,0.12);
    --danger: #E74C3C;
    --danger-bg: rgba(231,76,60,0.12);
    --info: #3498DB;
    --info-bg: rgba(52,152,219,0.12);
    --bg-main: #F5F7FA;
    --bg-card: #FFFFFF;
    --bg-card-hover: #F0EDFF;
    --border: #D4D0F6;
    --border-strong: #B8B0F0;
    --border-hover: #6C5CE7;
    --text-primary: #2D3436;
    --text-secondary: #636E72;
    --radius-sm: 8px;
    --radius-md: 12px;
    --radius-lg: 16px;
}

/* ── Global ────────────────────────────────────────────────────────── */
.stApp {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    background: #F5F7FA;
}

/* ── Hero banner ───────────────────────────────────────────────────── */
.hero-banner {
    background: linear-gradient(135deg, #6C5CE7 0%, #5541D7 50%, #3D2FA0 100%);
    background-size: 200% 200%;
    animation: gradient-shift 10s ease infinite;
    border-radius: var(--radius-lg);
    padding: 1.8rem 2rem;
    margin-bottom: 1.5rem;
    border: none;
    position: relative;
    overflow: hidden;
    box-shadow: 0 4px 20px rgba(108,92,231,0.3);
}
.hero-title {
    font-size: 1.8rem;
    font-weight: 800;
    color: #fff;
    margin: 0 0 0.3rem;
    letter-spacing: -0.5px;
    position: relative;
    z-index: 1;
}
.hero-sub {
    font-size: 0.9rem;
    color: rgba(255,255,255,0.8);
    margin: 0;
    max-width: 550px;
    line-height: 1.5;
    position: relative;
    z-index: 1;
}

/* ── Metric cards ──────────────────────────────────────────────────── */
.metric-card {
    background: var(--bg-card);
    border: 2px solid var(--border);
    border-radius: var(--radius-md);
    padding: 1rem 0.8rem;
    text-align: center;
    transition: all 0.25s ease;
    animation: fadeInUp 0.4s ease-out both;
}
.metric-card:hover {
    transform: translateY(-3px);
    border-color: var(--border-hover);
    box-shadow: 0 4px 20px rgba(124,111,255,0.2);
    background: var(--bg-card-hover);
}
.metric-value {
    font-size: 1.6rem;
    font-weight: 800;
    color: var(--accent);
}
.metric-label {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: var(--text-secondary);
    margin-top: 0.2rem;
    font-weight: 600;
}

/* ── Glass panel ───────────────────────────────────────────────────── */
.glass-panel {
    background: var(--bg-card);
    border: 2px solid var(--border);
    border-radius: var(--radius-md);
    padding: 1.2rem;
    margin-bottom: 0.8rem;
    transition: all 0.25s ease;
}
.glass-panel:hover {
    border-color: var(--border-hover);
}
.glass-panel h4 {
    margin-top: 0;
    margin-bottom: 0.4rem;
    font-size: 0.95rem;
    font-weight: 700;
    color: var(--text-primary) !important;
}
.glass-panel ul {
    padding-left: 1.2rem;
    line-height: 1.8;
    margin-bottom: 0;
}
.glass-panel li {
    color: var(--text-secondary) !important;
    font-size: 0.85rem;
}

/* ── Feature card ──────────────────────────────────────────────────── */
.feature-card {
    background: var(--bg-card);
    border: 2px solid var(--border);
    border-radius: var(--radius-md);
    padding: 1.1rem;
    margin-bottom: 0.6rem;
    transition: all 0.25s ease;
    animation: fadeInUp 0.4s ease-out both;
}
.feature-card:hover {
    transform: translateY(-2px);
    border-color: var(--border-hover);
    box-shadow: 0 4px 16px rgba(124,111,255,0.15);
}
.feature-card .feature-icon {
    font-size: 1.5rem;
    margin-bottom: 0.3rem;
    display: block;
}
.feature-card .feature-title {
    font-weight: 700;
    font-size: 0.88rem;
    color: var(--text-primary);
    margin-bottom: 0.2rem;
}
.feature-card .feature-desc {
    font-size: 0.78rem;
    color: var(--text-secondary);
    line-height: 1.4;
}

/* ── File row ──────────────────────────────────────────────────────── */
.file-row {
    display: flex;
    align-items: center;
    padding: 0.55rem 0.8rem;
    border-radius: var(--radius-sm);
    margin-bottom: 3px;
    border: 1px solid var(--border);
    background: var(--bg-card);
    transition: all 0.2s ease;
}
.file-row:hover {
    background: var(--bg-card-hover);
    border-color: var(--border-hover);
    transform: translateX(3px);
}
.file-icon { font-size: 1.1rem; margin-right: 0.6rem; }
.file-name {
    flex: 1;
    font-weight: 500;
    font-size: 0.85rem;
    color: var(--text-primary);
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
}
.file-meta {
    font-size: 0.72rem;
    color: var(--text-secondary);
    white-space: nowrap;
}

/* ── Folder card ───────────────────────────────────────────────────── */
.folder-card {
    display: flex;
    align-items: center;
    gap: 0.8rem;
    background: var(--bg-card);
    border: 2px solid var(--border);
    border-radius: var(--radius-sm);
    padding: 0.6rem 1rem;
    margin-bottom: 5px;
    transition: all 0.2s ease;
}
.folder-card:hover {
    background: var(--bg-card-hover);
    border-color: var(--border-hover);
    transform: translateX(3px);
}
.folder-card .folder-name {
    flex: 1;
    font-weight: 600;
    font-size: 0.85rem;
    color: var(--text-primary);
}
.folder-card .folder-id {
    font-family: 'Cascadia Code', 'Fira Code', monospace;
    font-size: 0.68rem;
    color: var(--accent-dark);
    background: #F0EDFF;
    padding: 0.15rem 0.45rem;
    border-radius: 4px;
    border: 1px solid var(--border);
}
.folder-card .folder-date {
    font-size: 0.7rem;
    color: var(--text-secondary);
}

/* ── Stepper ───────────────────────────────────────────────────────── */
.step-container {
    background: var(--bg-card);
    border: 2px solid var(--border);
    border-radius: var(--radius-md);
    padding: 1rem;
    margin-bottom: 0.8rem;
}
.step-header {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    margin-bottom: 0.6rem;
}
.step-number {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 28px;
    height: 28px;
    border-radius: 50%;
    background: var(--accent);
    color: #fff;
    font-weight: 700;
    font-size: 0.75rem;
    flex-shrink: 0;
}
.step-number.done {
    background: var(--success);
}
.step-title {
    font-weight: 600;
    font-size: 0.88rem;
    color: var(--text-primary);
}

/* ── Copy input card ───────────────────────────────────────────────── */
.copy-input-card {
    background: var(--bg-card);
    border: 2px solid var(--border);
    border-radius: var(--radius-md);
    padding: 1rem;
    transition: all 0.25s ease;
}
.copy-input-card:hover {
    border-color: var(--border-hover);
}
.copy-input-card h4 {
    margin: 0;
    font-weight: 700;
    font-size: 0.88rem;
}

/* ── Timeline ──────────────────────────────────────────────────────── */
.timeline-item {
    border-left: 3px solid var(--accent);
    padding: 0.6rem 0.8rem;
    margin-left: 0.5rem;
    margin-bottom: 0.5rem;
    border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
    background: var(--bg-card);
    border-top: 1px solid var(--border);
    border-right: 1px solid var(--border);
    border-bottom: 1px solid var(--border);
    transition: all 0.2s ease;
}
.timeline-item:hover {
    background: var(--bg-card-hover);
    border-left-color: var(--accent-light);
}
.timeline-time { font-size: 0.7rem; color: var(--text-secondary); }
.timeline-title { font-weight: 600; margin: 0.1rem 0; font-size: 0.85rem; color: var(--text-primary); }

/* ── Badge ─────────────────────────────────────────────────────────── */
.badge {
    display: inline-flex;
    align-items: center;
    gap: 0.25rem;
    padding: 0.2rem 0.65rem;
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 600;
    border: 1px solid;
}
.badge-success { background: var(--success-bg); color: var(--success); border-color: rgba(52,211,153,0.3); }
.badge-warning { background: var(--warning-bg); color: var(--warning); border-color: rgba(251,191,36,0.3); }
.badge-danger  { background: var(--danger-bg);  color: var(--danger);  border-color: rgba(248,113,113,0.3); }
.badge-info    { background: var(--info-bg);     color: var(--info);    border-color: rgba(96,165,250,0.3); }

/* ── Sidebar ───────────────────────────────────────────────────────── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #2D1B69 0%, #1E0F4B 100%);
    border-right: 2px solid rgba(108,92,231,0.3);
}
section[data-testid="stSidebar"] .badge-success { color: var(--success) !important; }
section[data-testid="stSidebar"] .badge-warning { color: var(--warning) !important; }
section[data-testid="stSidebar"] .badge-danger  { color: var(--danger) !important; }
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 { color: #FFFFFF !important; }
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] li,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] div:not([data-testid]) { color: #E2E8F0 !important; }
section[data-testid="stSidebar"] .timeline-item {
    background: rgba(255,255,255,0.07) !important;
    border-left: 3px solid var(--accent-light) !important;
    border-top: 1px solid rgba(162,155,254,0.2) !important;
    border-right: 1px solid rgba(162,155,254,0.2) !important;
    border-bottom: 1px solid rgba(162,155,254,0.2) !important;
}
section[data-testid="stSidebar"] .timeline-item:hover {
    background: rgba(255,255,255,0.12) !important;
}
section[data-testid="stSidebar"] .timeline-title { color: #FFFFFF !important; font-size: 0.82rem !important; }
section[data-testid="stSidebar"] .timeline-time  { color: rgba(200,190,255,0.7) !important; font-size: 0.7rem !important; }
section[data-testid="stSidebar"] button { color: #FFFFFF !important; }
section[data-testid="stSidebar"] .step-title { color: #FFFFFF !important; }
section[data-testid="stSidebar"] .step-container {
    border-color: rgba(162,155,254,0.35);
    background: rgba(255,255,255,0.06);
}
section[data-testid="stSidebar"] .empty-state {
    background: rgba(255,255,255,0.05) !important;
    border-color: rgba(162,155,254,0.25) !important;
}

/* ── Sidebar info/warning/error boxes ──────────────────────────────── */
section[data-testid="stSidebar"] [data-testid="stNotification"] {
    background: rgba(255,255,255,0.08) !important;
    border: 2px solid rgba(162,155,254,0.3) !important;
    border-radius: var(--radius-sm) !important;
    padding: 0.7rem 0.8rem !important;
}
section[data-testid="stSidebar"] [data-testid="stNotification"] p,
section[data-testid="stSidebar"] [data-testid="stNotification"] span,
section[data-testid="stSidebar"] [data-testid="stNotification"] div {
    color: #DBEAFE !important;
    font-size: 0.82rem !important;
    line-height: 1.45 !important;
}
section[data-testid="stSidebar"] [data-testid="stNotification"] code {
    color: #FDE68A !important;
    background: rgba(251,191,36,0.15) !important;
    padding: 0.1rem 0.35rem !important;
    border-radius: 4px !important;
    font-size: 0.78rem !important;
}

/* ── Sidebar alert (stAlert) ───────────────────────────────────────── */
section[data-testid="stSidebar"] .stAlert {
    background: rgba(255,255,255,0.08) !important;
    border: 2px solid rgba(162,155,254,0.3) !important;
    border-radius: var(--radius-sm) !important;
}
section[data-testid="stSidebar"] .stAlert p,
section[data-testid="stSidebar"] .stAlert span,
section[data-testid="stSidebar"] .stAlert div {
    color: #DBEAFE !important;
}
section[data-testid="stSidebar"] .stAlert code {
    color: #FDE68A !important;
    background: rgba(251,191,36,0.15) !important;
}

/* ── Sidebar success alert ─────────────────────────────────────────── */
section[data-testid="stSidebar"] [data-testid="stNotificationSuccess"],
section[data-testid="stSidebar"] .stSuccess {
    background: rgba(52,211,153,0.12) !important;
    border-color: rgba(52,211,153,0.35) !important;
}
section[data-testid="stSidebar"] [data-testid="stNotificationSuccess"] p,
section[data-testid="stSidebar"] [data-testid="stNotificationSuccess"] span,
section[data-testid="stSidebar"] .stSuccess p {
    color: #A7F3D0 !important;
}

/* ── Sidebar code block ────────────────────────────────────────────── */
section[data-testid="stSidebar"] [data-testid="stCode"],
section[data-testid="stSidebar"] pre,
section[data-testid="stSidebar"] .stCodeBlock {
    background: rgba(0,0,0,0.25) !important;
    border: 2px solid rgba(162,155,254,0.25) !important;
    border-radius: var(--radius-sm) !important;
    padding: 0.6rem 0.7rem !important;
}
section[data-testid="stSidebar"] [data-testid="stCode"] code,
section[data-testid="stSidebar"] pre code,
section[data-testid="stSidebar"] .stCodeBlock code {
    color: #E2E8F0 !important;
    font-size: 0.72rem !important;
    word-break: break-all !important;
    white-space: pre-wrap !important;
}

/* ── Sidebar text input ────────────────────────────────────────────── */
section[data-testid="stSidebar"] .stTextInput > div > div > input {
    background: rgba(0,0,0,0.2) !important;
    border: 2px solid rgba(162,155,254,0.3) !important;
    color: #E2E8F0 !important;
    font-size: 0.82rem !important;
    border-radius: var(--radius-sm) !important;
}
section[data-testid="stSidebar"] .stTextInput > div > div > input::placeholder {
    color: rgba(255,255,255,0.4) !important;
    opacity: 1 !important;
}
section[data-testid="stSidebar"] .stTextInput > div > div > input:focus {
    border-color: var(--accent-light) !important;
    box-shadow: 0 0 0 2px rgba(162,155,254,0.25) !important;
}

/* ── Sidebar caption ───────────────────────────────────────────────── */
section[data-testid="stSidebar"] .stCaption,
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #94A3B8 !important;
    font-size: 0.75rem !important;
    line-height: 1.4 !important;
}
section[data-testid="stSidebar"] .stCaption code,
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] code {
    color: #FDE68A !important;
    background: rgba(251,191,36,0.12) !important;
    padding: 0.1rem 0.3rem !important;
    border-radius: 3px !important;
    font-size: 0.72rem !important;
}

/* ── Sidebar file uploader fix ─────────────────────────────────────── */
section[data-testid="stSidebar"] [data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.08);
    border: 2px solid rgba(162,155,254,0.3);
    border-radius: var(--radius-sm);
    padding: 0.8rem;
}
section[data-testid="stSidebar"] [data-testid="stFileUploader"] section {
    border: 2px dashed rgba(162,155,254,0.4) !important;
    border-radius: var(--radius-sm) !important;
    background: rgba(0,0,0,0.2) !important;
    padding: 0.8rem !important;
}
section[data-testid="stSidebar"] [data-testid="stFileUploader"] section small {
    color: rgba(255,255,255,0.6) !important;
    font-size: 0.75rem !important;
}
/* Uploaded file name & details */
section[data-testid="stSidebar"] [data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] {
    color: #FFFFFF !important;
}
section[data-testid="stSidebar"] [data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] span,
section[data-testid="stSidebar"] [data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] small,
section[data-testid="stSidebar"] [data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] div {
    color: #E2E8F0 !important;
}
section[data-testid="stSidebar"] [data-testid="stFileUploader"] [data-testid="stFileUploaderFileName"] {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}
section[data-testid="stSidebar"] [data-testid="stFileUploader"] [data-testid="stFileUploaderFileSize"] {
    color: rgba(200,190,255,0.7) !important;
}
section[data-testid="stSidebar"] [data-testid="stFileUploader"] button {
    background: linear-gradient(135deg, #A29BFE 0%, #6C5CE7 100%) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    font-size: 0.82rem !important;
    padding: 0.45rem 1.2rem !important;
    letter-spacing: 0.02em !important;
    box-shadow: 0 3px 12px rgba(108,92,231,0.4) !important;
    transition: all 0.25s ease !important;
}
section[data-testid="stSidebar"] [data-testid="stFileUploader"] button:hover {
    background: linear-gradient(135deg, #6C5CE7 0%, #5541D7 100%) !important;
    box-shadow: 0 4px 18px rgba(108,92,231,0.55) !important;
    transform: translateY(-1px) !important;
}
section[data-testid="stSidebar"] [data-testid="stFileUploader"] span[data-testid="stFileUploaderDropzoneInstructions"] {
    color: #FFFFFF !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
}

/* ── Tabs ──────────────────────────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.3rem;
    background: var(--bg-card);
    border-radius: var(--radius-sm) var(--radius-sm) 0 0;
    padding: 0.4rem 0.4rem 0;
    border: 2px solid var(--border);
    border-bottom: none;
}
.stTabs [data-baseweb="tab"] {
    border-radius: var(--radius-sm) var(--radius-sm) 0 0;
    padding: 0.5rem 1.2rem;
    font-weight: 600;
    font-size: 0.82rem;
    transition: all 0.2s ease;
}
.stTabs [data-baseweb="tab"]:hover {
    background: rgba(124,111,255,0.1);
}
.stTabs [aria-selected="true"] {
    background: rgba(124,111,255,0.18) !important;
    border-bottom: 2px solid var(--accent) !important;
}

/* ── Input overrides ───────────────────────────────────────────────── */
.stTextInput > div > div > input {
    border-radius: var(--radius-sm) !important;
    border: 2px solid var(--border) !important;
    background: #FFFFFF !important;
    color: var(--text-primary) !important;
    font-size: 0.85rem !important;
    padding: 0.5rem 0.75rem !important;
    transition: all 0.2s ease !important;
}
.stTextInput > div > div > input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(108,92,231,0.15) !important;
}

/* ── Button overrides ──────────────────────────────────────────────── */
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #6C5CE7, #5541D7) !important;
    border: 2px solid #6C5CE7 !important;
    border-radius: var(--radius-sm) !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    padding: 0.45rem 1.2rem !important;
    transition: all 0.25s ease !important;
}
.stButton > button[kind="primary"]:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 16px rgba(108,92,231,0.3) !important;
}
.stButton > button {
    border-radius: var(--radius-sm) !important;
    border: 2px solid var(--border) !important;
    font-size: 0.85rem !important;
    transition: all 0.2s ease !important;
}
.stButton > button:hover {
    border-color: var(--border-hover) !important;
    background: var(--bg-card-hover) !important;
}

/* ── Expander ──────────────────────────────────────────────────────── */
.streamlit-expanderHeader {
    border: 2px solid var(--border) !important;
    border-radius: var(--radius-sm) !important;
    background: var(--bg-card) !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
}

/* ── Progress bar ──────────────────────────────────────────────────── */
.stProgress > div > div > div {
    background: linear-gradient(90deg, var(--accent), var(--accent-light)) !important;
    border-radius: 999px !important;
}

/* ── Welcome card ──────────────────────────────────────────────────── */
.welcome-card {
    background: var(--bg-card);
    border: 2px solid var(--border);
    border-radius: var(--radius-lg);
    padding: 2rem 1.5rem;
    text-align: center;
    animation: fadeInUp 0.4s ease-out;
}
.welcome-card .welcome-icon {
    font-size: 2.5rem;
    margin-bottom: 0.6rem;
    display: block;
}
.welcome-card .welcome-title {
    font-size: 1.1rem;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 0.3rem;
}
.welcome-card .welcome-desc {
    font-size: 0.85rem;
    color: var(--text-secondary);
    line-height: 1.5;
    max-width: 420px;
    margin: 0 auto;
}

/* ── Architecture diagram ──────────────────────────────────────────── */
.arch-layer {
    background: var(--bg-card);
    border: 2px solid var(--border);
    border-radius: var(--radius-sm);
    padding: 0.7rem 1rem;
    margin-bottom: 0.3rem;
    text-align: center;
    transition: all 0.2s ease;
}
.arch-layer:hover {
    border-color: var(--border-hover);
    background: var(--bg-card-hover);
}
.arch-layer .arch-title {
    font-size: 0.85rem;
    color: var(--text-primary);
    font-weight: 700;
}
.arch-layer .arch-sub {
    font-size: 0.72rem;
    color: var(--text-secondary);
    margin-top: 0.1rem;
}
.arch-connector {
    text-align: center;
    color: var(--accent);
    font-size: 1rem;
    margin: 0;
    line-height: 1.2;
}

/* ── Empty state ───────────────────────────────────────────────────── */
.empty-state {
    text-align: center;
    padding: 2rem 1rem;
    border: 2px dashed var(--border);
    border-radius: var(--radius-md);
    background: #FAFAFE;
}
.empty-state .empty-icon {
    font-size: 2rem;
    margin-bottom: 0.5rem;
    display: block;
    opacity: 0.5;
}
.empty-state .empty-text {
    font-size: 0.85rem;
    color: var(--text-secondary);
}

/* ── Section heading with border ───────────────────────────────────── */
.section-box {
    border: 2px solid var(--border);
    border-radius: var(--radius-md);
    padding: 1.2rem;
    background: var(--bg-card);
    margin-bottom: 1rem;
}

/* ── Footer ────────────────────────────────────────────────────────── */
.app-footer {
    text-align: center;
    padding: 2rem 0 1rem;
    color: var(--text-secondary);
    font-size: 0.78rem;
    border-top: 1px solid var(--border);
    margin-top: 2rem;
}
.tech-badge {
    display: inline-block;
    padding: 0.2rem 0.6rem;
    border: 1px solid var(--border);
    border-radius: 999px;
    font-size: 0.7rem;
    margin: 0.15rem;
    color: var(--text-secondary);
    background: var(--bg-card);
    transition: all 0.2s ease;
}
.tech-badge:hover {
    border-color: var(--accent);
    color: var(--accent);
    background: #F0EDFF;
}

/* ── Scrollbar ─────────────────────────────────────────────────────── */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(108,92,231,0.25); border-radius: 999px; }
::-webkit-scrollbar-thumb:hover { background: rgba(108,92,231,0.45); }

/* ── Stagger delays ────────────────────────────────────────────────── */
.metric-card:nth-child(1) { animation-delay: 0.05s; }
.metric-card:nth-child(2) { animation-delay: 0.1s; }
.metric-card:nth-child(3) { animation-delay: 0.15s; }
.metric-card:nth-child(4) { animation-delay: 0.2s; }
</style>
"""
