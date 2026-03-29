"""
Custom CSS theme for Google Drive Manager.
"""

CUSTOM_CSS = """
<style>
/* ── Import fonts ──────────────────────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

/* ── Root variables ────────────────────────────────────────────────── */
:root {
    --accent: #6C63FF;
    --accent-light: #8B83FF;
    --accent-dark: #524AE0;
    --success: #00C851;
    --warning: #FFB300;
    --danger: #FF4444;
    --bg-card: rgba(255,255,255,0.05);
    --border: rgba(255,255,255,0.08);
}

/* ── Global ────────────────────────────────────────────────────────── */
.stApp { font-family: 'Inter', sans-serif; }

/* ── Hero banner ───────────────────────────────────────────────────── */
.hero-banner {
    background: linear-gradient(135deg, #6C63FF 0%, #3F3D8F 50%, #1A1A2E 100%);
    border-radius: 20px;
    padding: 2.5rem 2rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
    box-shadow: 0 20px 60px rgba(108,99,255,0.3);
}
.hero-banner::before {
    content: '';
    position: absolute;
    top: -50%;
    right: -20%;
    width: 400px;
    height: 400px;
    background: radial-gradient(circle, rgba(255,255,255,0.08) 0%, transparent 70%);
    border-radius: 50%;
}
.hero-title {
    font-size: 2.4rem;
    font-weight: 700;
    color: #fff;
    margin: 0 0 0.5rem;
    letter-spacing: -0.5px;
}
.hero-sub {
    font-size: 1.05rem;
    color: rgba(255,255,255,0.75);
    margin: 0;
    max-width: 600px;
}

/* ── Metric cards ──────────────────────────────────────────────────── */
.metric-card {
    background: var(--bg-card);
    backdrop-filter: blur(10px);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.4rem 1.2rem;
    text-align: center;
    transition: transform 0.2s, box-shadow 0.2s;
}
.metric-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 40px rgba(108,99,255,0.15);
}
.metric-value {
    font-size: 2rem;
    font-weight: 700;
    background: linear-gradient(135deg, var(--accent), var(--accent-light));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.metric-label {
    font-size: 0.82rem;
    text-transform: uppercase;
    letter-spacing: 1px;
    opacity: 0.6;
    margin-top: 0.3rem;
}

/* ── Glass panel ───────────────────────────────────────────────────── */
.glass-panel {
    background: var(--bg-card);
    backdrop-filter: blur(10px);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1rem;
}

/* ── File row ──────────────────────────────────────────────────────── */
.file-row {
    display: flex;
    align-items: center;
    padding: 0.65rem 0.8rem;
    border-radius: 10px;
    margin-bottom: 4px;
    transition: background 0.15s;
}
.file-row:hover { background: rgba(108,99,255,0.08); }
.file-icon { font-size: 1.3rem; margin-right: 0.7rem; }
.file-name { flex: 1; font-weight: 500; font-size: 0.92rem; }
.file-meta { font-size: 0.78rem; opacity: 0.5; }

/* ── Timeline ──────────────────────────────────────────────────────── */
.timeline-item {
    border-left: 3px solid var(--accent);
    padding: 0.8rem 1.2rem;
    margin-left: 1rem;
    margin-bottom: 0.6rem;
    border-radius: 0 10px 10px 0;
    background: var(--bg-card);
}
.timeline-time { font-size: 0.75rem; opacity: 0.5; }
.timeline-title { font-weight: 600; margin: 0.2rem 0; }

/* ── Status badge ──────────────────────────────────────────────────── */
.badge {
    display: inline-block;
    padding: 0.2rem 0.7rem;
    border-radius: 999px;
    font-size: 0.75rem;
    font-weight: 600;
}
.badge-success { background: rgba(0,200,81,0.15); color: var(--success); }
.badge-warning { background: rgba(255,179,0,0.15); color: var(--warning); }
.badge-danger  { background: rgba(255,68,68,0.15);  color: var(--danger); }

/* ── Sidebar polish ────────────────────────────────────────────────── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #2B2D42 0%, #3A3D5C 100%);
}
section[data-testid="stSidebar"] * {
    color: #E0E0E0 !important;
}
section[data-testid="stSidebar"] .badge-success {
    color: var(--success) !important;
}
section[data-testid="stSidebar"] .badge-warning {
    color: var(--warning) !important;
}
section[data-testid="stSidebar"] .badge-danger {
    color: var(--danger) !important;
}
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}
section[data-testid="stSidebar"] .timeline-title {
    color: #FFFFFF !important;
}
section[data-testid="stSidebar"] .timeline-time {
    color: #A0A0B8 !important;
}
section[data-testid="stSidebar"] button {
    color: #FFFFFF !important;
}

/* ── Tabs ──────────────────────────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] { gap: 0.5rem; }
.stTabs [data-baseweb="tab"] {
    border-radius: 10px 10px 0 0;
    padding: 0.6rem 1.4rem;
    font-weight: 600;
}

/* ── Tree view indent ──────────────────────────────────────────────── */
.tree-item { padding-left: calc(var(--depth, 0) * 1.5rem); }

/* ── Footer ────────────────────────────────────────────────────────── */
.app-footer {
    text-align: center;
    padding: 2rem 0 1rem;
    opacity: 0.5;
    font-size: 0.82rem;
}
.tech-badge {
    display: inline-block;
    padding: 0.2rem 0.65rem;
    border: 1px solid var(--border);
    border-radius: 999px;
    font-size: 0.72rem;
    margin: 0.2rem;
    opacity: 0.7;
}
</style>
"""
