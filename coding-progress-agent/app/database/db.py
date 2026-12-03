import sqlite3
from pathlib import Path

SCHEMA = '''
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS user_profiles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    platform TEXT NOT NULL CHECK(platform IN ('leetcode', 'codechef', 'codeforces')),
    username TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(platform, username)
);

CREATE TABLE IF NOT EXISTS platform_snapshots (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    platform TEXT NOT NULL CHECK(platform IN ('leetcode', 'codechef', 'codeforces')),
    total_solved INTEGER,
    current_rating REAL,
    fetched_at TEXT NOT NULL,
    data_status TEXT NOT NULL DEFAULT 'verified',
    source_note TEXT
);

CREATE TABLE IF NOT EXISTS solved_problems (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    platform TEXT NOT NULL CHECK(platform IN ('leetcode', 'codechef', 'codeforces')),
    problem_id TEXT NOT NULL,
    first_accepted_at TEXT NOT NULL,
    recorded_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(platform, problem_id)
);

CREATE TABLE IF NOT EXISTS spreadsheet_schemas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    schema_signature TEXT NOT NULL UNIQUE,
    workbook_sheet_name TEXT NOT NULL,
    mapping_json TEXT NOT NULL,
    approved INTEGER NOT NULL DEFAULT 0 CHECK(approved IN (0, 1)),
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS update_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    run_id TEXT NOT NULL,
    status TEXT NOT NULL,
    workbook_name TEXT,
    details TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_solved_platform_date
ON solved_problems(platform, first_accepted_at);

CREATE INDEX IF NOT EXISTS idx_snapshots_platform_fetched
ON platform_snapshots(platform, fetched_at);
'''

def initialise_database(database_path: Path | str) -> None:
    path = Path(database_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as connection:
        connection.executescript(SCHEMA)
        connection.commit()

def get_connection(database_path: Path | str) -> sqlite3.Connection:
    path = Path(database_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection
