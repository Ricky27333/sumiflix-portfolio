"""FastAPI backend for Konduri Sumiyonu's SUMIFLIX (Netflix-themed) portfolio."""

from __future__ import annotations

import json
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import List

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.database import get_connection, init_db
from app.schemas import (
    AwardOut,
    CatalogOut,
    ExperienceOut,
    LikeOut,
    MessageCreate,
    MessageOut,
    ProfileOut,
    ProjectOut,
    SkillOut,
    WatchlistOut,
    WatchlistToggleIn,
)
from app.seed import seed_database

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"


@asynccontextmanager
async def lifespan(_app: FastAPI):
    """Initialize SQLite schema and seed portfolio catalog on startup."""
    init_db()
    seed_database()
    yield


app = FastAPI(
    title="SUMIFLIX — Konduri Sumiyonu Portfolio",
    description="Netflix-themed Python Full-Stack Portfolio powered by FastAPI + SQLite.",
    version="2.0.0",
    lifespan=lifespan,
)

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


def _row_to_project(row) -> ProjectOut:
    return ProjectOut(
        id=row["id"],
        slug=row["slug"],
        title=row["title"],
        subtitle=row["subtitle"],
        category=row["category"],
        period=row["period"],
        match_score=row["match_score"],
        badge=row["badge"],
        duration_label=row["duration_label"],
        tech_stack=json.loads(row["tech_stack_json"]),
        live_url=row["live_url"],
        summary=row["summary"],
        highlights=json.loads(row["highlights_json"]),
        theme_color=row["theme_color"],
        likes_count=row["likes_count"],
    )


@app.get("/", include_in_schema=False)
def serve_home() -> FileResponse:
    """Serve the SUMIFLIX web interface."""
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/health")
def health_check() -> dict:
    """Health check endpoint used by Railway and monitoring."""
    with get_connection() as conn:
        projects_loaded = conn.execute("SELECT COUNT(*) FROM projects").fetchone()[0]
    return {"status": "ok", "service": "sumiflix", "projects_loaded": projects_loaded}


@app.get("/api/catalog", response_model=CatalogOut)
def get_catalog() -> CatalogOut:
    """Return complete SUMIFLIX catalog (profile, projects, skills, experiences, awards)."""
    with get_connection() as conn:
        profile_row = conn.execute("SELECT * FROM profile WHERE id = 1").fetchone()
        if not profile_row:
            raise HTTPException(status_code=500, detail="Portfolio profile not seeded.")

        project_rows = conn.execute(
            "SELECT * FROM projects ORDER BY sort_order ASC, id ASC"
        ).fetchall()
        skill_rows = conn.execute(
            "SELECT * FROM skills ORDER BY sort_order ASC, id ASC"
        ).fetchall()
        exp_rows = conn.execute(
            "SELECT * FROM experiences ORDER BY sort_order ASC, id ASC"
        ).fetchall()
        award_rows = conn.execute(
            "SELECT * FROM awards ORDER BY sort_order ASC, id ASC"
        ).fetchall()

    profile = ProfileOut(
        name=profile_row["name"],
        headline=profile_row["headline"],
        email=profile_row["email"],
        phone=profile_row["phone"],
        summary=profile_row["summary"],
        bytexl_score=profile_row["bytexl_score"],
        bytexl_rank=profile_row["bytexl_rank"],
        github_url=profile_row["github_url"],
        linkedin_url=profile_row["linkedin_url"],
        bytexl_url=profile_row["bytexl_url"],
    )

    return CatalogOut(
        profile=profile,
        projects=[_row_to_project(r) for r in project_rows],
        skills=[
            SkillOut(
                id=r["id"],
                name=r["name"],
                category=r["category"],
                verified_on=r["verified_on"],
                tagline=r["tagline"],
                description=r["description"],
                level=r["level"],
            )
            for r in skill_rows
        ],
        experiences=[
            ExperienceOut(
                id=r["id"],
                title=r["title"],
                organization=r["organization"],
                kind=r["kind"],
                period=r["period"],
                location=r["location"],
                badge=r["badge"],
                description=r["description"],
                highlights=json.loads(r["highlights_json"]),
            )
            for r in exp_rows
        ],
        awards=[
            AwardOut(
                id=r["id"],
                title=r["title"],
                event_name=r["event_name"],
                rank_label=r["rank_label"],
                year_label=r["year_label"],
            )
            for r in award_rows
        ],
    )


@app.get("/api/projects/{slug}", response_model=ProjectOut)
def get_project_detail(slug: str) -> ProjectOut:
    """Return details for a specific project by slug."""
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM projects WHERE slug = ?", (slug,)).fetchone()
    if not row:
        raise HTTPException(status_code=404, detail=f"Project '{slug}' not found.")
    return _row_to_project(row)


@app.post("/api/projects/{slug}/like", response_model=LikeOut)
def like_project(slug: str) -> LikeOut:
    """Increment thumbs-up endorsement count for a project in SQLite."""
    with get_connection() as conn:
        row = conn.execute(
            "SELECT likes_count FROM projects WHERE slug = ?", (slug,)
        ).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail=f"Project '{slug}' not found.")

        new_count = row["likes_count"] + 1
        conn.execute(
            "UPDATE projects SET likes_count = ? WHERE slug = ?", (new_count, slug)
        )
    return LikeOut(slug=slug, likes_count=new_count)


@app.get("/api/watchlist/{session_id}", response_model=WatchlistOut)
def get_watchlist(session_id: str) -> WatchlistOut:
    """Fetch a visitor's saved My List items."""
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT item_key FROM watchlist WHERE session_id = ? ORDER BY id ASC",
            (session_id,),
        ).fetchall()
    return WatchlistOut(session_id=session_id, items=[r["item_key"] for r in rows])


@app.post("/api/watchlist/toggle", response_model=WatchlistOut)
def toggle_watchlist_item(payload: WatchlistToggleIn) -> WatchlistOut:
    """Add or remove an item from the visitor's My List in SQLite."""
    now_iso = datetime.now(timezone.utc).isoformat()
    with get_connection() as conn:
        existing = conn.execute(
            "SELECT id FROM watchlist WHERE session_id = ? AND item_key = ?",
            (payload.session_id, payload.item_key),
        ).fetchone()
        if existing:
            conn.execute("DELETE FROM watchlist WHERE id = ?", (existing["id"],))
        else:
            conn.execute(
                "INSERT INTO watchlist (session_id, item_key, created_at) VALUES (?, ?, ?)",
                (payload.session_id, payload.item_key, now_iso),
            )
        rows = conn.execute(
            "SELECT item_key FROM watchlist WHERE session_id = ? ORDER BY id ASC",
            (payload.session_id,),
        ).fetchall()
    return WatchlistOut(session_id=payload.session_id, items=[r["item_key"] for r in rows])


@app.get("/api/messages", response_model=List[MessageOut])
def list_messages(limit: int = 12) -> List[MessageOut]:
    """Return recent visitor inquiries without exposing private emails."""
    safe_limit = max(1, min(limit, 50))
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT id, sender_name, role_context, subject, body, created_at
            FROM messages
            ORDER BY id DESC
            LIMIT ?
            """,
            (safe_limit,),
        ).fetchall()
    return [
        MessageOut(
            id=r["id"],
            sender_name=r["sender_name"],
            role_context=r["role_context"],
            subject=r["subject"],
            body=r["body"],
            created_at=r["created_at"],
        )
        for r in rows
    ]


@app.post("/api/messages", response_model=MessageOut, status_code=201)
def create_message(payload: MessageCreate) -> MessageOut:
    """Save a recruiter/client contact message in SQLite."""
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO messages (sender_name, sender_email, role_context, subject, body, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                payload.sender_name,
                payload.sender_email,
                payload.role_context,
                payload.subject,
                payload.body,
                now_iso,
            ),
        )
        new_id = cursor.lastrowid

    return MessageOut(
        id=new_id,
        sender_name=payload.sender_name,
        role_context=payload.role_context,
        subject=payload.subject,
        body=payload.body,
        created_at=now_iso,
    )
