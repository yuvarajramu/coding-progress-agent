# Coding Progress Agent

A local Python application that collects daily competitive-programming progress,
previews safe Excel updates, and later orchestrates the workflow with an AI agent.

## Current milestone: Phase 1
Phase 1 establishes the project structure, configuration, SQLite persistence,
logging, and a basic health-check entry point. Platform connectors and Excel
writing are intentionally not implemented yet.

## Requirements
- Python 3.11+
- Windows, macOS, or Linux

## Setup (Windows PowerShell)
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python -m app.main
```

If PowerShell blocks activation, use:
```powershell
.\.venv\Scripts\python.exe -m app.main
```

## Phase 1 output
- Validated environment configuration
- SQLite database initialisation
- Database tables for profiles, snapshots, accepted problems,
  spreadsheet schemas, and update logs
- Basic application startup and logging

## Important safety rules
- No platform passwords or session cookies are stored.
- No spreadsheet is modified in Phase 1.
- Future spreadsheet updates must be previewed and explicitly approved.
- Unknown or ambiguous student rows / columns must stop the update.
- Daily problem counts are unique accepted problems in the IST calendar day.
- Ratings represent the current rating observed at fetch time.

## Planned phases
1. Foundation and database
2. LeetCode, CodeChef, Codeforces connectors
3. Daily accepted-problem calculation
4. Excel workbook inspection and semantic column mapping
5. Validation, preview, backup, write and read-back verification
6. Agent orchestration
7. User interface and one-click launcher
8. Automated tests and deployment
