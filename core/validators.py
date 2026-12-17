from __future__ import annotations

import re
from datetime import date
from typing import Optional

from pydantic import BaseModel, Field, field_validator

from config.settings import SWISS_CANTONS

_EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$")
_PLZ_RE = re.compile(r"^\d{4}$")


class ProfileInput(BaseModel):
    full_name: str = Field(default="", max_length=150)
    street: str = Field(default="", max_length=200)
    postal_code: str = Field(default="", max_length=4)
    city: str = Field(default="", max_length=100)
    canton: str = Field(default="", max_length=2)
    phone: str = Field(default="", max_length=40)
    email: str = Field(default="", max_length=150)
    birth_date: str = Field(default="", max_length=10)
    nationality: str = Field(default="", max_length=80)
    languages: list[str] = Field(default_factory=list)
    interests: str = Field(default="", max_length=2000)
    experience_summary: str = Field(default="", max_length=4000)
    career_goal: str = Field(default="", max_length=1500)
    base_motivation_text: str = Field(default="", max_length=12000)
    linkedin_url: str = Field(default="", max_length=300)
    github_url: str = Field(default="", max_length=300)
    portfolio_url: str = Field(default="", max_length=300)

    @field_validator("postal_code")
    @classmethod
    def check_plz(cls, value: str) -> str:
        val = value.strip()
        if val and not _PLZ_RE.match(val):
            raise ValueError("Schweizer PLZ muss aus genau 4 Ziffern bestehen.")
        return val

    @field_validator("canton")
    @classmethod
    def check_canton(cls, value: str) -> str:
        val = value.strip().upper()
        if val and val not in SWISS_CANTONS:
            raise ValueError(f"Unbekannter Schweizer Kanton: {val}")
        return val

    @field_validator("email")
    @classmethod
    def check_email(cls, value: str) -> str:
        val = value.strip()
        if val and not _EMAIL_RE.match(val):
            raise ValueError("Ungültige E-Mail-Adresse.")
        return val

    @field_validator("birth_date")
    @classmethod
    def check_birth_date(cls, value: str) -> str:
        val = value.strip()
        if val:
            date.fromisoformat(val)
        return val

    @field_validator("linkedin_url", "github_url", "portfolio_url")
    @classmethod
    def check_url(cls, value: str) -> str:
        val = value.strip()
        if val and not (val.startswith("https://") or val.startswith("http://")):
            raise ValueError("URL muss mit https:// oder http:// beginnen.")
        return val


class GradeInput(BaseModel):
    period_label: str = Field(min_length=2, max_length=120)
    subject: str = Field(min_length=1, max_length=120)
    grade_value: float = Field(ge=1.0, le=6.0)
    scale_max: float = Field(default=6.0, ge=4.0, le=10.0)
    notes: str = Field(default="", max_length=500)

    @field_validator("grade_value")
    @classmethod
    def check_range_with_scale(cls, value: float, info) -> float:
        scale_max = info.data.get("scale_max", 6.0) if info.data else 6.0
        if value > scale_max:
            raise ValueError(f"Note darf nicht grösser als {scale_max} sein.")
        return round(value, 2)


class CertificateInput(BaseModel):
    title: str = Field(min_length=2, max_length=180)
    issuer: str = Field(default="", max_length=180)
    issue_date: str = Field(default="", max_length=30)
    description: str = Field(default="", max_length=1000)
    document_id: Optional[int] = None


class SkillInput(BaseModel):
    category: str = Field(pattern="^(technical|soft_skill|language|tool|other)$")
    name: str = Field(min_length=1, max_length=120)
    proficiency: str = Field(default="", max_length=60)
    notes: str = Field(default="", max_length=400)