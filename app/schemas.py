"""Pydantic schemas for SUMIFLIX Netflix-themed portfolio API."""

from __future__ import annotations

from typing import List
from pydantic import BaseModel, Field, field_validator


class ProfileOut(BaseModel):
    name: str
    headline: str
    email: str
    phone: str
    summary: str
    bytexl_score: int
    bytexl_rank: str
    github_url: str
    linkedin_url: str
    bytexl_url: str


class ProjectOut(BaseModel):
    id: int
    slug: str
    title: str
    subtitle: str
    category: str
    period: str
    match_score: int
    badge: str
    duration_label: str
    tech_stack: List[str]
    live_url: str
    summary: str
    highlights: List[str]
    theme_color: str
    likes_count: int


class SkillOut(BaseModel):
    id: int
    name: str
    category: str
    verified_on: str
    tagline: str
    description: str
    level: int


class ExperienceOut(BaseModel):
    id: int
    title: str
    organization: str
    kind: str
    period: str
    location: str
    badge: str
    description: str
    highlights: List[str]


class AwardOut(BaseModel):
    id: int
    title: str
    event_name: str
    rank_label: str
    year_label: str


class CatalogOut(BaseModel):
    profile: ProfileOut
    projects: List[ProjectOut]
    skills: List[SkillOut]
    experiences: List[ExperienceOut]
    awards: List[AwardOut]


class WatchlistToggleIn(BaseModel):
    session_id: str = Field(..., min_length=3, max_length=80)
    item_key: str = Field(..., min_length=2, max_length=80)


class WatchlistOut(BaseModel):
    session_id: str
    items: List[str]


class LikeOut(BaseModel):
    slug: str
    likes_count: int


class MessageCreate(BaseModel):
    sender_name: str = Field(..., min_length=2, max_length=80)
    sender_email: str = Field(..., min_length=5, max_length=120)
    role_context: str = Field(default="Recruiter", max_length=60)
    subject: str = Field(..., min_length=2, max_length=120)
    body: str = Field(..., min_length=5, max_length=1500)

    @field_validator("sender_email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        cleaned = value.strip()
        if "@" not in cleaned or "." not in cleaned.split("@")[-1]:
            raise ValueError("Please provide a valid email address.")
        return cleaned

    @field_validator("sender_name", "role_context", "subject", "body")
    @classmethod
    def clean_non_empty(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Field cannot be blank.")
        return cleaned


class MessageOut(BaseModel):
    id: int
    sender_name: str
    role_context: str
    subject: str
    body: str
    created_at: str
