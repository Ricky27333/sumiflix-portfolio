"""Idempotent resume seed data for Konduri Sumiyonu's SUMIFLIX portfolio."""

from __future__ import annotations

import json
from app.database import get_connection


PROFILE_DATA = {
    "id": 1,
    "name": "Konduri Sumiyonu",
    "headline": "ECE Undergrad • AIoT, Embedded Systems & Python Full-Stack",
    "email": "rickt2733@gmail.com, sumiyonukonduri@gmail.com",
    "phone": "8008370274",
    "summary": (
        "ECE student at QIS College of Engineering and Technology, graduating in 2028, "
        "with hands-on experience in fiber-optic networking, embedded systems, web development, "
        "and IoT applications. Completed internships as a Splicer/Technician at Pioneer Online "
        "and in Web Development, gaining practical technical experience. Developed projects in "
        "Developed projects in AIoT-Based Smart Vertical Farming and Indoor Air Quality Monitoring, "
        "alongside web development work including Anchor Cafe, demonstrating skills in hardware "
        "interfacing, sensor integration, and full-stack automation. Skilled in C, Python, "
        "and Image Processing."
    ),
    "github_url": "https://github.com/Ricky27333",
    "linkedin_url": "https://www.linkedin.com/in/sumiyon-konduri",
    "bytexl_url": "https://app.bytexl.ai/@kondurisumiyonu",
    "hackerrank_url": "https://www.hackerrank.com/profile/ricky27333",
}

PROJECTS_DATA = [
    {
        "slug": "aiot-vertical-farming",
        "title": "AIoT Vertical Farming (AgriNeX)",
        "subtitle": "Flagship Original • Multi-Soil Pole + AI Crop Intelligence",
        "category": "AIoT / Full-Stack",
        "period": "Feb 2026 – Sep 2026",
        "match_score": 99,
        "badge": "4K AIoT",
        "duration_label": "Flagship Series",
        "tech_stack": ["MERN Stack", "AI", "IoT", "Machine Learning", "Image Processing", "Embedded"],
        "live_url": "https://agrinex.vercel.app/",
        "summary": (
            "Designed an AIoT-driven smart vertical farming system integrating AI, IoT, "
            "machine learning, and image processing on a space-efficient multi-soil vertical pole."
        ),
        "highlights": [
            "Structured a multi-soil arrangement on a single vertical pole to support space-efficient cultivation and automated crop/resource monitoring.",
            "Designed an AIoT-driven smart vertical farming concept integrating AI, IoT, and machine learning for intelligent crop monitoring and automated resource management.",
        ],
        "theme_color": "#16a34a",
        "likes_count": 24,
        "sort_order": 1,
    },
    {
        "slug": "skin-cancer-detection",
        "title": "Skin Cancer Detection (ML Model)",
        "subtitle": "Machine Learning • Hugging Face Spaces App",
        "category": "Machine Learning / AI",
        "period": "ML Project",
        "match_score": 97,
        "badge": "ML LIVE",
        "duration_label": "AI Model",
        "tech_stack": ["Python", "Machine Learning", "Image Processing", "Hugging Face"],
        "live_url": "https://huggingface.co/spaces/sumiyon/SkinCancerDetection123456789",
        "summary": (
            "Machine learning image-classification model built for skin cancer detection and "
            "deployed as an interactive Hugging Face Spaces web app."
        ),
        "highlights": [
            "Built and trained a machine learning skin lesion detection model with Python and image processing.",
            "Deployed the live inference demo on Hugging Face Spaces for real-time testing.",
        ],
        "theme_color": "#e50914",
        "likes_count": 21,
        "sort_order": 2,
    },
    {
        "slug": "indoor-air-quality-monitoring",
        "title": "Indoor Air Quality Monitoring",
        "subtitle": "Hardware Telemetry • Sensor Integration & Automation",
        "category": "IoT & Sensors",
        "period": "IoT Build",
        "match_score": 96,
        "badge": "IoT HD",
        "duration_label": "Hardware Build",
        "tech_stack": ["IoT", "Sensors", "Embedded C", "Hardware Interfacing"],
        "live_url": "",
        "summary": (
            "Real-time indoor environmental monitoring build showcasing hardware interfacing, "
            "sensor integration, and automated air quality alerts."
        ),
        "highlights": [
            "Engineered reliable hardware interfacing and sensor integration for indoor air quality tracking.",
            "Built automated sensor reading loops and threshold monitoring for environmental awareness.",
        ],
        "theme_color": "#0284c7",
        "likes_count": 18,
        "sort_order": 3,
    },
    {
        "slug": "freelance-cafe-website",
        "title": "Anchor Cafe (Freelance Cafe Website)",
        "subtitle": "Client Web Delivery • Live Render Deployment",
        "category": "Web Development",
        "period": "Freelance",
        "match_score": 94,
        "badge": "WEB LIVE",
        "duration_label": "Client Feature",
        "tech_stack": ["HTML", "CSS", "Web Development"],
        "live_url": "https://anchor-cafe-google-one.onrender.com/",
        "summary": (
            "Custom responsive cafe website (Anchor Cafe) designed and delivered during freelance "
            "web development work."
        ),
        "highlights": [
            "Translated client requirements into a clean, responsive web presence for Anchor Cafe.",
            "Crafted semantic HTML and CSS layouts tailored for cafe visitors and online orders.",
        ],
        "theme_color": "#e11d48",
        "likes_count": 14,
        "sort_order": 4,
    },
]

SKILLS_DATA = [
    {
        "name": "Python",
        "category": "Core Languages",
        "verified_on": "Verified on byteXL",
        "tagline": "Backend APIs, Scripting & ML",
        "description": "Verified on byteXL. Used across FastAPI backends, automation, and ML workflows.",
        "level": 92,
        "sort_order": 1,
    },
    {
        "name": "C & C++",
        "category": "Core Languages",
        "verified_on": "Verified on byteXL",
        "tagline": "Algorithms & Systems Foundations",
        "description": "Verified on byteXL. Strong foundation in structured programming, pointers, and algorithmic problem solving.",
        "level": 88,
        "sort_order": 2,
    },
    {
        "name": "Embedded C & Arduino",
        "category": "Hardware & IoT",
        "verified_on": "Hardware Projects",
        "tagline": "Microcontrollers & Sensors",
        "description": "Hands-on hardware interfacing, microcontroller control, and IoT sensor integration.",
        "level": 86,
        "sort_order": 3,
    },
    {
        "name": "DBMS & MySQL",
        "category": "Data & Backend",
        "verified_on": "Verified on byteXL",
        "tagline": "Relational Schemas & SQL",
        "description": "Verified on byteXL. Relational database design, SQL querying, and persistent app storage.",
        "level": 85,
        "sort_order": 4,
    },
    {
        "name": "Machine Learning & Image Processing",
        "category": "AI & Signal",
        "verified_on": "AICTE EduSkills & AgriNeX",
        "tagline": "Intelligent Crop & Data Models",
        "description": "Applied ML and image processing for crop health monitoring in AIoT Vertical Farming.",
        "level": 82,
        "sort_order": 5,
    },
    {
        "name": "HTML, CSS & MERN Stack",
        "category": "Web & Full-Stack",
        "verified_on": "Internships & Projects",
        "tagline": "Responsive Frontends & Web Apps",
        "description": "Frontend craft and full-stack integration across AgriNeX and the Freelance Cafe Website.",
        "level": 85,
        "sort_order": 6,
    },
    {
        "name": "Fiber-Optic Networking",
        "category": "Hardware & IoT",
        "verified_on": "Pioneer Online",
        "tagline": "Splicing & Field Diagnostics",
        "description": "Practical field experience as Splicer/Technician at Pioneer Online in Secunderabad.",
        "level": 85,
        "sort_order": 7,
    },
    {
        "name": "Aptitude & Problem Solving",
        "category": "Core Stats",
        "verified_on": "Verified on byteXL",
        "tagline": "Quantitative & Logical Reasoning",
        "description": "Verified quantitative and analytical aptitude on byteXL.",
        "level": 87,
        "sort_order": 8,
    },
]

EXPERIENCES_DATA = [
    {
        "title": "Splicer / Technician",
        "organization": "Pioneer Online",
        "kind": "Experience",
        "period": "Jun 2024 – Nov 2024",
        "location": "Secunderabad, Telangana",
        "badge": "INTERNSHIP",
        "description": "Hands-on fiber-optic networking internship gaining practical technical and field diagnostics experience.",
        "highlights": [
            "Performed practical fiber-optic splicing and technician field tasks.",
            "Built real-world operational discipline in telecom/network infrastructure.",
        ],
        "sort_order": 1,
    },
    {
        "title": "Web Development Internship & Freelance",
        "organization": "Web Development",
        "kind": "Experience",
        "period": "Internship & Freelance",
        "location": "India",
        "badge": "WEB DEV",
        "description": "Completed Web Development internship and built custom web experiences including a Freelance Cafe Website.",
        "highlights": [
            "Delivered responsive HTML/CSS frontend builds.",
            "Applied practical web development workflows from design to delivery.",
        ],
        "sort_order": 2,
    },
    {
        "title": "B.Tech — Electronics & Communication Engineering",
        "organization": "QIS College of Engineering and Technology",
        "kind": "Education",
        "period": "Jul 2025 – Jun 2028",
        "location": "Ongole, Andhra Pradesh",
        "badge": "GPA 7.1",
        "description": "Pursuing B.Tech in ECE (Class of 2028) at QIS College of Engineering and Technology.",
        "highlights": [
            "Current GPA: 7.1",
            "Focus: Embedded Systems, AIoT, and Full-Stack Development",
        ],
        "sort_order": 3,
    },
    {
        "title": "Diploma — Electronics & Communication Engineering",
        "organization": "Amrita Sai Institute of Science and Technology",
        "kind": "Education",
        "period": "Jul 2022 – Apr 2025",
        "location": "Bathinapadu, Andhra Pradesh",
        "badge": "GRADE 8",
        "description": "Completed ECE Diploma with a grade of 8, establishing strong hardware and embedded foundations.",
        "highlights": [
            "Grade: 8",
            "Location: Gani Atkuru Rd, Bathinapadu, AP 521180",
        ],
        "sort_order": 4,
    },
    {
        "title": "AI-ML Virtual Internship",
        "organization": "AICTE EduSkills (India Edu Program & Google for Developers)",
        "kind": "Certification",
        "period": "Jun 2026",
        "location": "Virtual",
        "badge": "CERTIFIED",
        "description": "Completed AI-ML Virtual Internship supported by India Edu Program & Google for Developers.",
        "highlights": ["Supported by Google for Developers & India Edu Program"],
        "sort_order": 5,
    },
    {
        "title": "BioMedical Signal Processing",
        "organization": "byteXL & IETE",
        "kind": "Certification",
        "period": "Apr 2026",
        "location": "Certification",
        "badge": "CERTIFIED",
        "description": "Completed BioMedical Signal Processing coursework with byteXL and The Institution of Electronics and Telecommunication Engineers.",
        "highlights": ["Joint program by byteXL & IETE"],
        "sort_order": 6,
    },
]

AWARDS_DATA = [
    {
        "title": "1st Prize — UDGHOSH",
        "event_name": "UDGHOSH, Chalapathi University",
        "rank_label": "1ST PRIZE",
        "year_label": "Winner",
        "sort_order": 1,
    },
    {
        "title": "1st Prize — VESHANA",
        "event_name": "VESHANA, Sasi Institute",
        "rank_label": "1ST PRIZE",
        "year_label": "Winner",
        "sort_order": 2,
    },
    {
        "title": "1st Prize — RISE FUSION 2026",
        "event_name": "RISE FUSION 2026, RISE Prakasam",
        "rank_label": "1ST PRIZE",
        "year_label": "2026",
        "sort_order": 3,
    },
    {
        "title": "3rd Prize — QIS Project Theme Expo",
        "event_name": "QIS Project Theme Expo",
        "rank_label": "3RD PRIZE",
        "year_label": "Expo",
        "sort_order": 4,
    },
]


def seed_database() -> None:
    """Seed SUMIFLIX database idempotently from Konduri Sumiyonu's resume."""
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO profile (
                id, name, headline, email, phone, summary,
                github_url, linkedin_url, bytexl_url, hackerrank_url
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                name=excluded.name,
                headline=excluded.headline,
                email=excluded.email,
                phone=excluded.phone,
                summary=excluded.summary,
                github_url=excluded.github_url,
                linkedin_url=excluded.linkedin_url,
                bytexl_url=excluded.bytexl_url,
                hackerrank_url=excluded.hackerrank_url
            """,
            (
                PROFILE_DATA["id"],
                PROFILE_DATA["name"],
                PROFILE_DATA["headline"],
                PROFILE_DATA["email"],
                PROFILE_DATA["phone"],
                PROFILE_DATA["summary"],
                PROFILE_DATA["github_url"],
                PROFILE_DATA["linkedin_url"],
                PROFILE_DATA["bytexl_url"],
                PROFILE_DATA["hackerrank_url"],
            ),
        )

        active_slugs = [p["slug"] for p in PROJECTS_DATA]
        slug_placeholders = ",".join("?" for _ in active_slugs)
        conn.execute(f"DELETE FROM projects WHERE slug NOT IN ({slug_placeholders})", active_slugs)
        conn.execute("DELETE FROM watchlist WHERE item_key = 'project:arduino-radar-detection'")

        conn.executemany(
            """
            INSERT INTO projects (
                slug, title, subtitle, category, period, match_score, badge,
                duration_label, tech_stack_json, live_url, summary,
                highlights_json, theme_color, likes_count, sort_order
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(slug) DO UPDATE SET
                title=excluded.title,
                subtitle=excluded.subtitle,
                category=excluded.category,
                period=excluded.period,
                match_score=excluded.match_score,
                badge=excluded.badge,
                duration_label=excluded.duration_label,
                tech_stack_json=excluded.tech_stack_json,
                live_url=excluded.live_url,
                summary=excluded.summary,
                highlights_json=excluded.highlights_json,
                theme_color=excluded.theme_color,
                sort_order=excluded.sort_order
            """,
            [
                (
                    p["slug"],
                    p["title"],
                    p["subtitle"],
                    p["category"],
                    p["period"],
                    p["match_score"],
                    p["badge"],
                    p["duration_label"],
                    json.dumps(p["tech_stack"]),
                    p["live_url"],
                    p["summary"],
                    json.dumps(p["highlights"]),
                    p["theme_color"],
                    p["likes_count"],
                    p["sort_order"],
                )
                for p in PROJECTS_DATA
            ],
        )

        active_skill_names = [s["name"] for s in SKILLS_DATA]
        skill_placeholders = ",".join("?" for _ in active_skill_names)
        conn.execute(
            f"DELETE FROM skills WHERE name NOT IN ({skill_placeholders})",
            active_skill_names,
        )
        conn.executemany(
            """
            INSERT INTO skills (
                name, category, verified_on, tagline, description, level, sort_order
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(name) DO UPDATE SET
                category=excluded.category,
                verified_on=excluded.verified_on,
                tagline=excluded.tagline,
                description=excluded.description,
                level=excluded.level,
                sort_order=excluded.sort_order
            """,
            [
                (
                    s["name"],
                    s["category"],
                    s["verified_on"],
                    s["tagline"],
                    s["description"],
                    s["level"],
                    s["sort_order"],
                )
                for s in SKILLS_DATA
            ],
        )

        conn.executemany(
            """
            INSERT INTO experiences (
                title, organization, kind, period, location, badge,
                description, highlights_json, sort_order
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(title, organization) DO UPDATE SET
                kind=excluded.kind,
                period=excluded.period,
                location=excluded.location,
                badge=excluded.badge,
                description=excluded.description,
                highlights_json=excluded.highlights_json,
                sort_order=excluded.sort_order
            """,
            [
                (
                    e["title"],
                    e["organization"],
                    e["kind"],
                    e["period"],
                    e["location"],
                    e["badge"],
                    e["description"],
                    json.dumps(e["highlights"]),
                    e["sort_order"],
                )
                for e in EXPERIENCES_DATA
            ],
        )

        active_award_titles = [a["title"] for a in AWARDS_DATA]
        award_placeholders = ",".join("?" for _ in active_award_titles)
        conn.execute(
            f"DELETE FROM awards WHERE title NOT IN ({award_placeholders})",
            active_award_titles,
        )
        conn.executemany(
            """
            INSERT INTO awards (title, event_name, rank_label, year_label, sort_order)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(title) DO UPDATE SET
                event_name=excluded.event_name,
                rank_label=excluded.rank_label,
                year_label=excluded.year_label,
                sort_order=excluded.sort_order
            """,
            [
                (a["title"], a["event_name"], a["rank_label"], a["year_label"], a["sort_order"])
                for a in AWARDS_DATA
            ],
        )
