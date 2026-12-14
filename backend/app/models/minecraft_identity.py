
from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Index,
    String,
    UniqueConstraint,
    Uuid,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class MinecraftIdentity(Base):
    __tablename__ = "minecraft_identities"

    __table_args__ = (
        UniqueConstraint(
            "platform",
            "external_id",
            name="uq_minecraft_identity_platform_external_id",
        ),
        Index("ix_minecraft_identities_user_id", "user_id"),
    )

    id: Mapped[UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid4,
    )

    user_id: Mapped[UUID] = mapped_column(
        Uuid,
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False,
    )

    platform: Mapped[str] = mapped_column(
        String(20),
        default="java",
        nullable=False,
    )

    external_id: Mapped[str] = mapped_column(
        String(128),
        nullable=False,
    )

    username: Mapped[str] = mapped_column(
        String(64),
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

