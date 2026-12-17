"""Idempotent resume seed data for Konduri Sumiyonu's SUMIFLIX portfolio."""

from __future__ import annotations

import json
from app.database import get_connection


PROFILE_DATA = {
    "id": 1,
    "name": "Konduri Sumiyonu",
    "headline": "ECE Undergrad • AIoT, Embedded Systems & Python Full-Stack",
    "email": "25495a0420@qiscet.edu.in",
    "phone": "8008370274",
    "summary": (
        "ECE student at QIS College of Engineering and Technology, graduating in 2028, "
        "with hands-on experience in fiber-optic networking, embedded systems, web development, "
        "and IoT applications. Completed internships as a Splicer/Technician at Pioneer Online "
        "and in Web Development, gaining practical technical experience. Developed projects in "
        "AIoT-Based Smart Vertical Farming, Indoor Air Quality Monitoring, and Arduino-Based Radar "
        "Detection, demonstrating skills in hardware interfacing, sensor integration, and automation. "
        "Skilled in C, Python, Embedded C, HTML, CSS, and MySQL, with knowledge of Machine Learning "
        "and Image Processing."
    ),
    "bytexl_score": 6440,
    "bytexl_rank": "Rank 7 in QIS",
    "github_url": "https://github.com/Ricky27333",
    "linkedin_url": "https://www.linkedin.com/in/sumiyon-konduri",
    "bytexl_url": "https://app.bytexl.ai/@kondurisumiyonu",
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
        "sort_order": 2,
    },
    {
        "slug": "arduino-radar-detection",
        "title": "Arduino-Based Radar Detection",
        "subtitle": "Embedded Automation • Sweeping Target Detection",
        "category": "Embedded Systems",
        "period": "Embedded Build",
        "match_score": 95,
        "badge": "EMBEDDED",
        "duration_label": "Hardware Build",
        "tech_stack": ["Arduino", "Embedded C", "Hardware Interfacing", "Automation"],
        "live_url": "",
        "summary": (
            "Automated target and obstacle detection radar built with Arduino, Embedded C, "
            "and synchronized sensor sweeping."
        ),
        "highlights": [
            "Implemented microcontroller hardware interfacing and automated radar sweep control.",
            "Demonstrated real-time proximity and angle detection for embedded automation.",
        ],
        "theme_color": "#10b981",
        "likes_count": 16,
        "sort_order": 3,
    },
    {
        "slug": "freelance-cafe-website",
        "title": "Freelance Cafe Website",
        "subtitle": "Client Web Delivery • Responsive UI & Web Craft",
        "category": "Web Development",
        "period": "Freelance",
        "match_score": 94,
        "badge": "WEB HD",
        "duration_label": "Client Feature",
        "tech_stack": ["HTML", "CSS", "Web Development"],
        "live_url": "",
        "summary": (
            "Custom responsive cafe showcase website designed and delivered during freelance "
            "web development work."
        ),
        "highlights": [
            "Translated client requirements into a clean, responsive web presence.",
            "Crafted semantic HTML and CSS layouts tailored for cafe visitors.",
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
        "description": "Verified on byteXL (Score 6440, Rank 7 in QIS). Used across FastAPI backends, automation, and ML workflows.",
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
        "description": "Hands-on hardware interfacing, radar sweep automation, and IoT sensor integration.",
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
        "tagline": "Rank 7 in QIS • Score 6440",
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
        "description": "Pursuing B.Tech in ECE (Class of 2028). Ranked #7 in QIS on byteXL with a score of 6440.",
        "highlights": [
            "Current GPA: 7.1",
            "byteXL Score: 6440 (Rank 7 in QIS)",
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
                bytexl_score, bytexl_rank, github_url, linkedin_url, bytexl_url
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                name=excluded.name,
                headline=excluded.headline,
                email=excluded.email,
                phone=excluded.phone,
                summary=excluded.summary,
                bytexl_score=excluded.bytexl_score,
                bytexl_rank=excluded.bytexl_rank,
                github_url=excluded.github_url,
                linkedin_url=excluded.linkedin_url,
                bytexl_url=excluded.bytexl_url
            """,
            (
                PROFILE_DATA["id"],
                PROFILE_DATA["name"],
                PROFILE_DATA["headline"],
                PROFILE_DATA["email"],
                PROFILE_DATA["phone"],
                PROFILE_DATA["summary"],
                PROFILE_DATA["bytexl_score"],
                PROFILE_DATA["bytexl_rank"],
                PROFILE_DATA["github_url"],
                PROFILE_DATA["linkedin_url"],
                PROFILE_DATA["bytexl_url"],
            ),
        )

        if conn.execute("SELECT COUNT(*) FROM projects").fetchone()[0] == 0:
            conn.executemany(
                """
                INSERT INTO projects (
                    slug, title, subtitle, category, period, match_score, badge,
                    duration_label, tech_stack_json, live_url, summary,
                    highlights_json, theme_color, likes_count, sort_order
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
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

        if conn.execute("SELECT COUNT(*) FROM skills").fetchone()[0] == 0:
            conn.executemany(
                """
                INSERT INTO skills (
                    name, category, verified_on, tagline, description, level, sort_order
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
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

        if conn.execute("SELECT COUNT(*) FROM experiences").fetchone()[0] == 0:
            conn.executemany(
                """
                INSERT INTO experiences (
                    title, organization, kind, period, location, badge,
                    description, highlights_json, sort_order
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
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

        if conn.execute("SELECT COUNT(*) FROM awards").fetchone()[0] == 0:
            conn.executemany(
                """
                INSERT INTO awards (title, event_name, rank_label, year_label, sort_order)
                VALUES (?, ?, ?, ?, ?)
                """,
                [
                    (a["title"], a["event_name"], a["rank_label"], a["year_label"], a["sort_order"])
                    for a in AWARDS_DATA
                ],
            )
