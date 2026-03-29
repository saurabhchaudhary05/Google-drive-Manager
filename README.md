<div align="center">

# ☁️ Google Drive Manager

### *Interactive Cloud File Management Suite*

A full-featured Google Drive management dashboard with **real-time storage analytics**, **deep folder insights**, **interactive visualizations**, and **one-click recursive folder copying** — powered by a modern glassmorphism UI.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Google Drive](https://img.shields.io/badge/Google%20Drive-API%20v3-4285F4?style=for-the-badge&logo=googledrive&logoColor=white)](https://developers.google.com/drive)
[![Plotly](https://img.shields.io/badge/Plotly-5.18+-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

---

**[🚀 Quick Start](#-quick-start)** · **[✨ Features](#-features)** · **[🧠 Approach](#-approach--methodology)** · **[🏗️ Architecture](#%EF%B8%8F-architecture)** · **[📂 Structure](#-project-structure)**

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

## ✨ Features

<table>
<tr>
<td width="50%">

### 📊 Storage Dashboard
- Live **gauge chart** for storage utilization
- **Donut breakdown** — Drive files vs Trash vs Free space
- 4 animated **KPI metric cards** with hover effects
- Personalized greeting with Google account name

</td>
<td width="50%">

### 🗂️ Folder Explorer
- **Full-text search** across all Drive files
- Browse all folders with **real-time filtering**
- One-click **copy folder IDs** to clipboard
- Last-modified timestamps for every folder

</td>
</tr>
<tr>
<td width="50%">

### 📈 Deep Folder Analytics
- **Recursive scanning** up to 5 levels deep
- **Bar chart** — file type distribution
- **Pie chart** — composition breakdown
- **Visual tree view** — folder structure with file counts

</td>
<td width="50%">

### 🚀 Folder Copy Tool
- Copy **entire folder trees** including subfolders
- Supports Google Docs, Sheets, Slides, & uploads
- **Real-time progress bar** with file names
- **Copy duration & item count** stats
- Optional **rename** during copy

</td>
</tr>
<tr>
<td width="50%">

### 📜 Activity Timeline
- Session-based copy **history log** in sidebar
- Timestamped entries with source → destination
- Items processed & duration per operation

</td>
<td width="50%">

### 🎨 Modern UI/UX
- **Glassmorphism** design with backdrop blur
- **Gradient hero banner** with radial glow
- **Animated metric cards** — hover to elevate
- Custom **Inter font** & purple accent theme
- **Tech stack badges** in footer

</td>
</tr>
</table>

---

## 🧠 Approach & Methodology

### 💡 The Idea
Build a **single-page application** that wraps the Google Drive API into an intuitive visual interface — turning raw API calls into interactive dashboards, charts, and one-click operations.

### 🔄 Development Workflow

```
Step 1 → Identify pain points with Google Drive's native UI
Step 2 → Design a modular architecture (UI ↔ API ↔ Config separation)
Step 3 → Implement OAuth 2.0 authentication flow
Step 4 → Build core API layer (GoogleDriveManager class)
Step 5 → Create interactive UI components per feature
Step 6 → Add Plotly visualizations for analytics
Step 7 → Apply glassmorphism CSS theme
Step 8 → Test with real Google Drive data
```

### 🔧 Technical Approach

| Layer | Responsibility | Key Decisions |
|-------|---------------|---------------|
| **Config** (`config.py`) | Constants, MIME mappings, API scopes | Centralized — change once, reflect everywhere |
| **Backend** (`drive_manager.py`) | All Google Drive API interactions | Single class with methods for auth, CRUD, analytics, copy |
| **UI** (`ui/*.py`) | One module per tab | Separation of concerns — each tab is independent |
| **Styles** (`styles.py`) | Complete CSS theme | Isolated from logic — easy to re-skin |
| **Entry** (`app.py`) | Wire everything together | ~40 lines — lean orchestrator pattern |

### 🔐 Authentication Flow

```
User clicks "Authenticate Now"
        │
        ▼
┌─────────────────────────┐
│  Check token.pickle     │──── Found & valid ──→ Use cached token
│  (cached credentials)   │
└─────────────────────────┘
        │ Not found / expired
        ▼
┌─────────────────────────┐
│  Load credentials.json  │
│  (OAuth client secret)  │
└─────────────────────────┘
        │
        ▼
┌─────────────────────────┐
│  Open browser for       │
│  Google OAuth consent    │
└─────────────────────────┘
        │
        ▼
┌─────────────────────────┐
│  Save token.pickle      │──→ Reuse in future sessions
│  Build Drive service    │
└─────────────────────────┘
```

### 📂 Recursive Copy Algorithm

```
copy_folder(source, destination)
    │
    ├── Create new folder in destination
    │
    ├── List all items in source folder
    │
    └── For each item:
            │
            ├── 📁 Folder? → copy_folder(item, new_folder)  ← RECURSE
            │
            └── 📄 File? → API copy to new_folder
                         → Update progress bar
                         → Log operation
```

### 📊 Analytics Engine

```
analyze_folder_deep(folder_id, depth=0)
    │
    ├── Fetch all items with size metadata
    │
    ├── For each item:
    │       ├── Classify by MIME type → increment counters
    │       ├── Accumulate file sizes
    │       └── If folder → RECURSE (depth + 1, max_depth = 5)
    │
    └── Return: { total_files, total_folders, total_size,
                   type_counts (Counter), tree structure }
                        │
                        ▼
              Plotly bar chart + pie chart + tree view
```

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        app.py                                │
│                    (Entry Point — 40 lines)                  │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐       │
│  │Dashboard │ │ Explorer │ │Analytics │ │Copy Tool │       │
│  │  ui/     │ │  ui/     │ │  ui/     │ │  ui/     │       │
│  │dashboard │ │explorer  │ │analytics │ │copy_tool │       │
│  │  .py     │ │  .py     │ │  .py     │ │  .py     │       │
│  └────┬─────┘ └────┬─────┘ └────┬─────┘ └────┬─────┘       │
│       │             │            │             │              │
│       └─────────────┴────────────┴─────────────┘              │
│                          │                                    │
│              ┌───────────▼───────────┐                        │
│              │   drive_manager.py    │                        │
│              │   (API Backend Layer) │                        │
│              │                       │                        │
│              │  • authenticate()     │                        │
│              │  • get_storage_info() │                        │
│              │  • search_files()     │                        │
│              │  • analyze_folder()   │                        │
│              │  • copy_folder()      │                        │
│              └───────────┬───────────┘                        │
│                          │                                    │
│              ┌───────────▼───────────┐                        │
│              │  Google Drive API v3  │                        │
│              │       (REST)          │                        │
│              └───────────────────────┘                        │
│                                                              │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐             │
│  │ config.py  │  │ styles.py  │  │  utils.py  │             │
│  │ Constants  │  │ CSS Theme  │  │  Helpers   │             │
│  └────────────┘  └────────────┘  └────────────┘             │
└─────────────────────────────────────────────────────────────┘
```

---

## 📂 Project Structure

```
google-drive-manager/
│
├── 📄 app.py                    # Entry point — lean orchestrator (~40 lines)
├── ⚙️ config.py                  # API scopes, MIME-type maps, constants
├── 🎨 styles.py                  # Complete glassmorphism CSS theme
├── 🔧 drive_manager.py           # GoogleDriveManager class (all API logic)
├── 🛠️ utils.py                   # Shared helpers (human_size, session state)
│
├── 📁 ui/                        # UI layer — one module per tab
│   ├── __init__.py
│   ├── sidebar.py               # Auth status, setup guide, activity timeline
│   ├── dashboard.py             # Storage KPIs, gauge & donut charts
│   ├── explorer.py              # File search, folder browser with filter
│   ├── analytics.py             # Deep scan, bar/pie charts, tree view
│   ├── copy_tool.py             # Recursive copy with progress & history
│   └── help_page.py             # Features, architecture, troubleshooting
│
├── 📋 requirements.txt           # Python dependencies
├── 📖 README.md                  # You are here!
├── 🔒 credentials.example.json   # Template for OAuth credentials
└── 🚫 .gitignore                 # Excludes credentials.json & token.pickle
```

> **Note:** `credentials.json` and `token.pickle` are **never committed** — they contain secrets.

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- A Google account
- Google Cloud project with Drive API enabled

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/google-drive-manager.git
cd google-drive-manager
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Set Up Google Cloud Credentials

<details>
<summary><b>📖 Click to expand step-by-step guide</b></summary>

1. Go to the [Google Cloud Console](https://console.cloud.google.com/)
2. **Create a new project** (or select existing)
3. Navigate to **APIs & Services** → **Library**
4. Search for **Google Drive API** → Click **Enable**
5. Go to **APIs & Services** → **Credentials**
6. Click **+ Create Credentials** → **OAuth client ID**
7. Application type: **Desktop app**
8. Click **Create** → **Download JSON**
9. Rename the downloaded file to `credentials.json`
10. Place it in the project root folder

</details>

### 4️⃣ Run the Application

```bash
streamlit run app.py
```

### 5️⃣ Authenticate

Click **🔐 Authenticate Now** in the sidebar → Browser opens → Sign in with Google → Done!

> Token is cached in `token.pickle` — you only authenticate **once**.

---

## 🛠️ Tech Stack

<div align="center">

| Technology | Purpose | Why This Choice |
|:---:|:---:|:---|
| ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) | Core Language | Industry standard, rich ecosystem |
| ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white) | Web Framework | Rapid prototyping, built-in widgets |
| ![Google Drive](https://img.shields.io/badge/Google%20Drive-4285F4?style=flat-square&logo=googledrive&logoColor=white) | Cloud Storage API | Official REST API, comprehensive coverage |
| ![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white) | Visualizations | Interactive charts, gauge/pie/bar support |
| ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white) | Data Processing | DataFrame operations for chart data |
| ![OAuth 2.0](https://img.shields.io/badge/OAuth-2.0-black?style=flat-square&logo=auth0&logoColor=white) | Authentication | Industry-standard secure auth flow |

</div>

---

## 🔒 Security

| Aspect | Implementation |
|--------|---------------|
| **Authentication** | OAuth 2.0 with Google-provided client libraries |
| **Credential Storage** | `credentials.json` excluded via `.gitignore` — never committed |
| **Token Storage** | `token.pickle` stored locally, excluded from version control |
| **Data Privacy** | Zero third-party data transmission — all operations are client ↔ Google API |
| **Permission Scope** | `drive` scope — required for copy operations; can be narrowed for read-only use |
| **Revocation** | Revoke anytime at [Google Account Permissions](https://myaccount.google.com/permissions) |

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

<div align="center">

**Built with ❤️ using Python, Streamlit & Google Drive API**

⭐ **Star this repo if you found it useful!** ⭐

</div>
