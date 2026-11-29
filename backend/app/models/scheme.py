from datetime import datetime

from sqlalchemy import Boolean, DateTime, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.db.database import Base


class Scheme(Base):
    __tablename__ = "schemes"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )
    eligibility_rules = relationship(
        "EligibilityRule",
        back_populates="scheme",
        cascade="all, delete-orphan",
    )

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        index=True,
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    ministry: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        index=True,
    )

    category: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
    )

    state_scope: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        default="Central",
        index=True,
    )

    benefits: Mapped[dict] = mapped_column(
        JSONB,
        nullable=False,
        default=dict,
    )

    required_documents: Mapped[list] = mapped_column(
        JSONB,
        nullable=False,
        default=list,
    )

    application_url: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )
    application_steps: Mapped[list] = mapped_column(
        JSONB,
        nullable=False,
        default=list,
    )

    official_source: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
    )

    last_verified_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
        index=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
    )