"""Automated tests for SUMIFLIX Netflix-themed Python Full-Stack portfolio."""

from __future__ import annotations

import os
import shutil
import subprocess
from html.parser import HTMLParser
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = ROOT_DIR / "static"


class _IdCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for k, v in attrs:
            if k == "id" and v:
                self.ids.add(v)


@pytest.fixture()
def client(tmp_path: Path):
    db_file = tmp_path / "test_sumiflix.db"
    os.environ["PORTFOLIO_DB_PATH"] = str(db_file)
    from app.main import app

    with TestClient(app) as c:
        yield c

    os.environ.pop("PORTFOLIO_DB_PATH", None)


def test_serves_sumiflix_frontend_and_assets(client: TestClient):
    res = client.get("/")
    assert res.status_code == 200
    assert "SUMIFLIX" in res.text

    for asset in [
        "/static/css/style.css",
        "/static/js/posters.js",
        "/static/js/app.js",
        "/static/images/konduri-hero.jpg",
    ]:
        r = client.get(asset)
        assert r.status_code == 200
        assert len(r.content) > 0


def test_html_contains_expected_netflix_ids():
    parser = _IdCollector()
    parser.feed((STATIC_DIR / "index.html").read_text(encoding="utf-8"))
    expected = {
        "profileGate",
        "appShell",
        "navbar",
        "heroPhoto",
        "projectsTrack",
        "skillsTrack",
        "experienceTrack",
        "awardsTrack",
        "myListTrack",
        "searchInput",
        "detailModalOverlay",
        "contactForm",
        "backendHealthText",
    }
    assert expected.issubset(parser.ids)


def test_js_syntax_with_node():
    node = shutil.which("node")
    if not node:
        pytest.skip("Node.js not available")
    for js_file in ["posters.js", "app.js"]:
        proc = subprocess.run(
            [node, "--check", str(STATIC_DIR / "js" / js_file)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert proc.returncode == 0, proc.stderr


def test_health_and_catalog(client: TestClient):
    health = client.get("/api/health")
    assert health.status_code == 200
    assert health.json() == {"status": "ok", "service": "sumiflix", "projects_loaded": 4}

    cat = client.get("/api/catalog")
    assert cat.status_code == 200
    data = cat.json()
    assert data["profile"]["name"] == "Konduri Sumiyonu"
    assert "rickt2733@gmail.com" in data["profile"]["email"]
    assert "sumiyonukonduri@gmail.com" in data["profile"]["email"]
    assert "25495a0420@qiscet.edu.in" not in data["profile"]["email"]
    assert (
        data["profile"]["hackerrank_url"]
        == "https://www.hackerrank.com/profile/ricky27333"
    )
    assert "bytexl_score" not in data["profile"]
    assert "bytexl_rank" not in data["profile"]
    assert len(data["projects"]) == 4
    assert all(p["slug"] != "arduino-radar-detection" for p in data["projects"])
    assert len(data["skills"]) == 8
    assert len(data["experiences"]) == 6
    assert len(data["awards"]) == 4

    agrinex = client.get("/api/projects/aiot-vertical-farming")
    assert agrinex.status_code == 200
    assert agrinex.json()["live_url"] == "https://agrinex.vercel.app/"

    skin_ml = client.get("/api/projects/skin-cancer-detection")
    assert skin_ml.status_code == 200
    assert (
        skin_ml.json()["live_url"]
        == "https://huggingface.co/spaces/sumiyon/SkinCancerDetection123456789"
    )

    anchor_cafe = client.get("/api/projects/freelance-cafe-website")
    assert anchor_cafe.status_code == 200
    assert anchor_cafe.json()["live_url"] == "https://anchor-cafe-google-one.onrender.com/"

    removed = client.get("/api/projects/arduino-radar-detection")
    assert removed.status_code == 404

    missing = client.get("/api/projects/unknown-show")
    assert missing.status_code == 404


def test_seeding_is_idempotent_with_no_duplicates(client: TestClient):
    from app.seed import seed_database

    seed_database()
    seed_database()

    data = client.get("/api/catalog").json()
    assert len(data["projects"]) == 4
    assert len(data["skills"]) == 8
    assert len(data["experiences"]) == 6
    assert len(data["awards"]) == 4
    skill_names = [s["name"] for s in data["skills"]]
    assert len(skill_names) == len(set(skill_names))


def test_watchlist_toggle_and_project_likes(client: TestClient):
    initial = client.get("/api/watchlist/viewer_1").json()
    assert initial["items"] == []

    added = client.post(
        "/api/watchlist/toggle",
        json={"session_id": "viewer_1", "item_key": "project:aiot-vertical-farming"},
    )
    assert added.status_code == 200
    assert added.json()["items"] == ["project:aiot-vertical-farming"]

    removed = client.post(
        "/api/watchlist/toggle",
        json={"session_id": "viewer_1", "item_key": "project:aiot-vertical-farming"},
    )
    assert removed.status_code == 200
    assert removed.json()["items"] == []

    before_likes = client.get("/api/projects/aiot-vertical-farming").json()["likes_count"]
    liked = client.post("/api/projects/aiot-vertical-farming/like")
    assert liked.status_code == 200
    assert liked.json()["likes_count"] == before_likes + 1


def test_messages_validation_and_privacy(client: TestClient):
    bad = client.post(
        "/api/messages",
        json={
            "sender_name": "HR",
            "sender_email": "invalid",
            "subject": "Hi",
            "body": "Hello there",
        },
    )
    assert bad.status_code == 422

    created = client.post(
        "/api/messages",
        json={
            "sender_name": "Hiring Lead",
            "sender_email": "lead@company.com",
            "role_context": "Recruiter",
            "subject": "Python Full-Stack Internship",
            "body": "Great SUMIFLIX presentation!",
        },
    )
    assert created.status_code == 201
    msg = created.json()
    assert "sender_email" not in msg

    listed = client.get("/api/messages").json()
    assert len(listed) == 1
    assert listed[0]["subject"] == "Python Full-Stack Internship"
    assert "sender_email" not in listed[0]
