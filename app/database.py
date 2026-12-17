"""SQLite database management for SUMIFLIX Netflix-themed portfolio."""

from __future__ import annotations

import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent / "portfolio.db"


def get_db_path() -> Path:
    """Return active SQLite database file path."""
    env_path = os.environ.get("PORTFOLIO_DB_PATH")
    if env_path:
        return Path(env_path)
    return DEFAULT_DB_PATH


@contextmanager
def get_connection() -> Iterator[sqlite3.Connection]:
    """Yield an initialized SQLite connection with Row mapping."""
    db_path = get_db_path()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db() -> None:
    """Create all SUMIFLIX tables if they do not exist."""
    with get_connection() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS profile (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                name TEXT NOT NULL,
                headline TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT NOT NULL,
                summary TEXT NOT NULL,
                github_url TEXT NOT NULL,
                linkedin_url TEXT NOT NULL,
                bytexl_url TEXT NOT NULL,
                hackerrank_url TEXT NOT NULL DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slug TEXT UNIQUE NOT NULL,
                title TEXT NOT NULL,
                subtitle TEXT NOT NULL,
                category TEXT NOT NULL,
                period TEXT NOT NULL,
                match_score INTEGER NOT NULL DEFAULT 98,
                badge TEXT NOT NULL DEFAULT 'HD',
                duration_label TEXT NOT NULL DEFAULT 'Series',
                tech_stack_json TEXT NOT NULL,
                live_url TEXT NOT NULL DEFAULT '',
                summary TEXT NOT NULL,
                highlights_json TEXT NOT NULL,
                theme_color TEXT NOT NULL DEFAULT '#e50914',
                likes_count INTEGER NOT NULL DEFAULT 0,
                sort_order INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS skills (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                category TEXT NOT NULL,
                verified_on TEXT NOT NULL DEFAULT '',
                tagline TEXT NOT NULL,
                description TEXT NOT NULL,
                level INTEGER NOT NULL DEFAULT 85,
                sort_order INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS experiences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                organization TEXT NOT NULL,
                kind TEXT NOT NULL,
                period TEXT NOT NULL,
                location TEXT NOT NULL,
                badge TEXT NOT NULL,
                description TEXT NOT NULL,
                highlights_json TEXT NOT NULL,
                sort_order INTEGER NOT NULL DEFAULT 0,
                UNIQUE(title, organization)
            );

            CREATE TABLE IF NOT EXISTS awards (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT UNIQUE NOT NULL,
                event_name TEXT NOT NULL,
                rank_label TEXT NOT NULL,
                year_label TEXT NOT NULL DEFAULT '2026',
                sort_order INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS watchlist (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                item_key TEXT NOT NULL,
                created_at TEXT NOT NULL,
                UNIQUE(session_id, item_key)
            );

            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sender_name TEXT NOT NULL,
                sender_email TEXT NOT NULL,
                role_context TEXT NOT NULL DEFAULT 'Recruiter',
                subject TEXT NOT NULL,
                body TEXT NOT NULL,
                created_at TEXT NOT NULL
            );

            DELETE FROM skills
            WHERE id NOT IN (SELECT MIN(id) FROM skills GROUP BY name);

            DELETE FROM experiences
            WHERE id NOT IN (SELECT MIN(id) FROM experiences GROUP BY title, organization);

            DELETE FROM awards
            WHERE id NOT IN (SELECT MIN(id) FROM awards GROUP BY title);

            CREATE UNIQUE INDEX IF NOT EXISTS idx_skills_name ON skills(name);
            CREATE UNIQUE INDEX IF NOT EXISTS idx_experiences_title_org ON experiences(title, organization);
            CREATE UNIQUE INDEX IF NOT EXISTS idx_awards_title ON awards(title);
            """
        )

        profile_cols = {
            row["name"] for row in conn.execute("PRAGMA table_info(profile)").fetchall()
        }
        if "hackerrank_url" not in profile_cols:
            conn.execute(
                "ALTER TABLE profile ADD COLUMN hackerrank_url TEXT NOT NULL DEFAULT ''"
            )
