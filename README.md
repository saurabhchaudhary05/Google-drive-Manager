<div align="center">

# ☁️ Google Drive Manager

### A Modern, Interactive Cloud File Management Suite

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Google Drive API](https://img.shields.io/badge/Google%20Drive-API%20v3-4285F4?style=for-the-badge&logo=googledrive&logoColor=white)](https://developers.google.com/drive)
[![OAuth 2.0](https://img.shields.io/badge/OAuth-2.0-EB5424?style=for-the-badge&logo=auth0&logoColor=white)](#-privacy--security)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](#-license)

**Explore, Analyze, and Copy** your Google Drive folders with real-time analytics, interactive charts, and one-click operations — all from a beautiful web interface.

[Features](#-features) · [Screenshots](#-screenshots) · [Quick Start](#-quick-start) · [Approach](#-approach--methodology) · [Architecture](#-architecture) · [Tech Stack](#-tech-stack)

</div>

---

## 🎯 Problem Statement

Managing files in Google Drive through the default web interface has limitations:

- ❌ **No storage analytics** — no visual breakdown of what's consuming space
- ❌ **No bulk folder copy** — can't duplicate entire folder trees natively
- ❌ **No deep folder insights** — can't see file-type distribution or nested structure at a glance
- ❌ **No unified dashboard** — scattered information, no single-pane-of-glass view

**This project solves all of that** with an interactive, self-hosted web dashboard.

---

## 📸 Screenshots

### Landing Page & Authentication
> Clean welcome screen with guided setup and self-service OAuth authentication

| Landing Page | Setup Guide |
|:---:|:---:|
| ![Landing Page](image/Screenshot%202026-04-05%20163523.png) | ![Setup Guide](image/Screenshot%202026-04-05%20163544.png) |

| Sidebar Auth Flow |
|:---:|
| ![Auth Flow](image/Screenshot%202026-04-05%20163613.png) |

### Dashboard & Analytics
> Real-time storage KPIs, utilization gauge, and breakdown charts — personalized with your Google account name

| Dashboard Overview | Full Dashboard with Charts |
|:---:|:---:|
| ![Dashboard](image/Screenshot%202026-04-05%20164129.png) | ![Charts](image/Screenshot%202026-04-05%20164203.png) |

### File Explorer
> Search files instantly, browse all folders with IDs, and filter through your entire Drive

| Folder Explorer | Loaded Folders (100+) |
|:---:|:---:|
| ![Explorer](image/Screenshot%202026-04-05%20164335.png) | ![Folders](image/Screenshot%202026-04-05%20164418.png) |

### Copy Tool
> Recursive folder copy with source/destination selection, rename support, and live progress

| Copy Tool |
|:---:|
| ![Copy Tool](image/Screenshot%202026-04-05%20164942.png) |

### Help & Documentation
> Built-in feature guide, privacy info, architecture diagram, and tech stack badges

| Help Page — Features | Privacy & Architecture |
|:---:|:---:|
| ![Help](image/Screenshot%202026-04-05%20164815.png) | ![Architecture](image/Screenshot%202026-04-05%20164829.png) |

---

## ✨ Features

<table>
<tr>
<td width="50%">

### 📊 Live Dashboard
- Real-time **storage KPIs** — used, available, utilization %, trash size
- **Gauge chart** with color-coded thresholds (green → yellow → red)
- **Donut breakdown** — Drive files vs. trash vs. free space
- **Recent Files** — last 15 modified files with icons, types, sizes, and dates
- Personalized greeting with your Google account name

</td>
<td width="50%">

### 📁 Folder Explorer
- **Instant full-text search** across your entire Google Drive
- **One-click folder loading** — browse all your folders
- **Live type-to-filter** through 100+ folders
- Folder cards with **name, ID, and last modified date**
- Empty states with helpful prompts

</td>
</tr>
<tr>
<td width="50%">

### 📈 Deep Folder Analytics
- **Recursive folder scanning** up to 5 levels deep
- **Bar chart** — file type distribution (horizontal, sorted)
- **Pie chart** — composition breakdown with Plotly interactivity
- **Visual folder tree** — hierarchical structure with file counts
- Analyze any folder by entering its ID

</td>
<td width="50%">

### 🚀 Recursive Copy Tool
- Copy **entire folder structures** including all subfolders and files
- Supports Google Docs, Sheets, Slides, and uploaded file types
- **Real-time progress bar** showing current file being copied
- **Duration & item count** stats on completion
- Optional **folder rename** during copy
- Copy history tracked in sidebar timeline

</td>
</tr>
<tr>
<td width="50%">

### 🔐 Self-Service Authentication
- **Session-based** — no server-side token storage
- **Multi-user scalable** — each user authenticates independently
- **3-step guided flow** — Upload JSON → Generate link → Paste code
- **Auto-refresh** — tokens refresh automatically
- **Switch accounts** — disconnect and re-authenticate anytime

</td>
<td width="50%">

### 🎨 Modern UI/UX
- **Dark gradient sidebar** + light main area design
- **Animated gradient hero banner**
- **Plotly-powered** responsive interactive charts
- **CSS animations** — smooth hover, transitions, micro-interactions
- **Recent Activity** — live Drive activity feed in sidebar
- In-app **Setup Guide** and **Help page**

</td>
</tr>
</table>

---

## 🧠 Approach & Methodology

### 💡 Design Philosophy

Build a **single-page application** that wraps the Google Drive API v3 into an intuitive visual interface — turning raw REST calls into interactive dashboards, charts, and one-click operations, while keeping authentication **session-based and multi-user ready**.

### 🔄 Development Workflow

```
1.  Identify → Pain points with Google Drive's native UI
2.  Design  → Modular architecture (UI ↔ Backend ↔ Config separation)
3.  Auth    → OAuth 2.0 flow with session-based credential storage
4.  Backend → GoogleDriveManager class wrapping all API operations
5.  UI      → Streamlit components per feature (tabs + sidebar)
6.  Charts  → Plotly visualizations for analytics & dashboard
7.  Theme   → Custom CSS (600+ lines) with glassmorphism design
8.  Test    → Real Google Drive data with multiple accounts
```

### 🔐 Authentication Flow

```
User uploads credentials.json via sidebar
        │
        ▼
┌──────────────────────────────┐
│  Parse client config         │
│  (installed / web type)      │
└──────────────────────────────┘
        │
        ▼
┌──────────────────────────────┐
│  Generate OAuth URL          │──→ User clicks link, signs in at Google
│  (google_auth_oauthlib.Flow) │
└──────────────────────────────┘
        │
        ▼
┌──────────────────────────────┐
│  User pastes auth code back  │
│  App exchanges for tokens    │
└──────────────────────────────┘
        │
        ▼
┌──────────────────────────────┐
│  Tokens stored in session    │──→ Never written to disk
│  state only (browser memory) │    Auto-refresh on expiry
│  Build Drive API service     │
└──────────────────────────────┘
```

> **Key Decision:** Session-based auth (no `token.pickle`) makes the app **scalable for multiple concurrent users** — each user's credentials are isolated in their browser session.

### 📂 Recursive Copy Algorithm

```
copy_folder(source_id, dest_id)
    │
    ├── Create new folder in destination
    │
    ├── List all items in source folder
    │
    └── For each item:
            │
            ├── 📁 Folder? → copy_folder(item, new_folder)  ← RECURSE
            │
            └── 📄 File?   → API copy to new_folder
                           → Update progress bar
                           → Log to copy history
```

### 📊 Analytics Deep Scan

```
analyze_folder(folder_id, depth=0, max_depth=5)
    │
    ├── Fetch all items with metadata (name, MIME, size)
    │
    ├── For each item:
    │       ├── Classify by MIME type → increment counters
    │       ├── Accumulate file sizes
    │       └── If folder & depth < max → RECURSE (depth + 1)
    │
    └── Return: { total_files, total_folders, total_size,
                   type_counts, hierarchical tree structure }
                        │
                        ▼
        Plotly bar chart + pie chart + folder tree view
```

### 🔧 Layer Responsibilities

| Layer | File | Responsibility |
|-------|------|---------------|
| **Entry** | `app.py` | Session restore, layout, tab routing (~40 lines) |
| **Backend** | `drive_manager.py` | All Google Drive API operations (auth, CRUD, analytics, copy) |
| **Config** | `config.py` | Scopes, MIME type mappings, file type helpers |
| **UI** | `ui/*.py` | One module per tab — dashboard, explorer, analytics, copy, help, sidebar |
| **Theme** | `styles.py` | 600+ lines of custom CSS — complete visual theme |
| **State** | `utils.py` | Session state initialization with safe defaults |

---

## 🏗 Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     Streamlit Frontend                           │
│                                                                  │
│  ┌───────────┐ ┌──────────┐ ┌───────────┐ ┌───────────┐        │
│  │ Dashboard │ │ Explorer │ │ Analytics │ │ Copy Tool │        │
│  │  KPIs &   │ │ Search & │ │ Charts &  │ │ Recursive │        │
│  │  Charts   │ │ Browse   │ │ Tree View │ │  Copy     │        │
│  └─────┬─────┘ └────┬─────┘ └─────┬─────┘ └─────┬─────┘        │
│        │             │             │              │               │
│        └─────────────┴─────────────┴──────────────┘               │
│                              │                                    │
│                 ┌────────────▼─────────────┐                      │
│                 │   GoogleDriveManager     │                      │
│                 │                          │                      │
│                 │  • authenticate()        │                      │
│                 │  • get_storage_info()    │                      │
│                 │  • search_files()        │                      │
│                 │  • get_recent_files()    │                      │
│                 │  • list_folders()        │                      │
│                 │  • analyze_folder()      │                      │
│                 │  • copy_folder()         │                      │
│                 └────────────┬─────────────┘                      │
│                              │                                    │
│                 ┌────────────▼─────────────┐                      │
│                 │   Google Drive API v3    │                      │
│                 │    REST · OAuth 2.0      │                      │
│                 └─────────────────────────┘                      │
│                                                                  │
│  ┌────────────┐   ┌────────────┐   ┌────────────┐               │
│  │ config.py  │   │ styles.py  │   │  utils.py  │               │
│  │ Constants  │   │ CSS Theme  │   │  Helpers   │               │
│  └────────────┘   └────────────┘   └────────────┘               │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.10+**
- A Google account
- A Google Cloud project with **Google Drive API** enabled

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/google-drive-manager.git
cd google-drive-manager
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Set Up Google Cloud Credentials

<details>
<summary><strong>📖 Click to expand step-by-step guide</strong></summary>
<br>

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create or select a project
3. **Enable Google Drive API:**
   - Navigate to `APIs & Services → Library`
   - Search for "Google Drive API" → Click **Enable**
4. **Create OAuth Credentials:**
   - Go to `APIs & Services → Credentials`
   - Click `+ Create Credentials → OAuth client ID`
   - Choose **Desktop app** as application type
   - Download the JSON file
5. **Configure OAuth Consent Screen:**
   - Go to `APIs & Services → OAuth consent screen`
   - Add your email as a **test user** (if app is in testing mode)

</details>

### 4️⃣ Run the App

```bash
streamlit run app.py
```

### 5️⃣ Authenticate in the App

1. **Upload** your downloaded `credentials.json` in the sidebar
2. Click **Generate Authorization Link**
3. **Sign in** to Google in the opened page
4. **Paste** the authorization code back into the app

---

## 🛠 Tech Stack

| Technology | Purpose |
|:----------:|---------|
| ![Python](https://img.shields.io/badge/-Python%203.10+-3776AB?style=flat-square&logo=python&logoColor=white) | Core language |
| ![Streamlit](https://img.shields.io/badge/-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white) | Web framework & UI components |
| ![Google Drive](https://img.shields.io/badge/-Drive%20API%20v3-4285F4?style=flat-square&logo=googledrive&logoColor=white) | Cloud storage REST API |
| ![Plotly](https://img.shields.io/badge/-Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white) | Interactive charts & visualizations |
| ![Pandas](https://img.shields.io/badge/-Pandas-150458?style=flat-square&logo=pandas&logoColor=white) | Data manipulation for analytics |
| ![OAuth 2.0](https://img.shields.io/badge/-OAuth%202.0-EB5424?style=flat-square&logo=auth0&logoColor=white) | Secure authentication |

---

## 📂 Project Structure

```
google-drive-manager/
│
├── 📄 app.py                    # Entry point — session restore, tab routing
├── ⚙️ config.py                  # API scopes, MIME mappings, constants
├── 🎨 styles.py                  # 600+ lines of custom CSS theme
├── 🔧 drive_manager.py           # GoogleDriveManager — all API operations
├── 🛠️ utils.py                   # Session state init & helper functions
│
├── 📁 ui/                        # UI layer — one module per feature
│   ├── __init__.py
│   ├── sidebar.py               # Auth flow, status, setup guide, activity feed
│   ├── dashboard.py             # Storage KPIs, gauge & donut charts, recent files
│   ├── explorer.py              # File search, folder browser with live filter
│   ├── analytics.py             # Deep scan, bar/pie charts, folder tree view
│   ├── copy_tool.py             # Recursive copy with progress & history
│   └── help_page.py             # Features, privacy, architecture, tech stack
│
├── 📋 requirements.txt           # Python dependencies
├── 🔒 credentials.example.json   # Template for OAuth credentials
├── 📸 image/                     # Screenshots for documentation
└── 🚫 .gitignore                 # Excludes secrets & cache files
```

---

## 🔒 Privacy & Security

| Principle | Implementation |
|-----------|---------------|
| **OAuth 2.0** | Industry-standard authentication — no password storage |
| **Session-only credentials** | Tokens live in browser session, **never written to disk** |
| **No third-party servers** | Direct communication between your browser and Google APIs |
| **User control** | Revoke access anytime from [Google Account Settings](https://myaccount.google.com/permissions) |
| **Auto-refresh tokens** | Seamless re-authentication without re-entering credentials |
| **No data collection** | Zero telemetry, no analytics, no tracking |

---

## ⚠️ Troubleshooting

| Issue | Solution |
|-------|----------|
| `403 access_denied` | Add your email as a **test user** in OAuth consent screen |
| `redirect_uri_mismatch` | Use **Desktop app** type when creating OAuth credentials |
| `Drive API not enabled` | Enable it: Cloud Console → APIs & Services → Library → Google Drive API |
| `invalid_client` | Re-download fresh `credentials.json` from Cloud Console |
| Session lost on refresh | Expected — re-authenticate via sidebar (session-based design) |
| Charts not showing | Ensure `plotly` is installed: `pip install plotly` |

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

---

## 📄 License

This project is licensed under the **MIT License**. See [LICENSE](LICENSE) for details.

---

<div align="center">

### Built with ❤️ using Python & Streamlit

⭐ **Star this repo** if you found it useful!

</div>
