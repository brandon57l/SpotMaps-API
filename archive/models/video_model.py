# SPOTQINGVIDEO/models/video_model.py
from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, List

from extensions import db
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey

# This check avoids circular imports while still allowing type hinting
if TYPE_CHECKING:
    from .user_model import User
    from .geopoint_model import GeoPoint
    from .transcription_model import TranscriptionSegment
    from .log_models import VideoViewLog

class Video(db.Model):
    __tablename__ = 'videos'

    id: Mapped[int] = mapped_column(primary_key=True)
    youtube_id: Mapped[str] = mapped_column(db.String(50), unique=True, nullable=False)
    title: Mapped[str] = mapped_column(db.String(200), nullable=False)
    description: Mapped[str | None] = mapped_column(db.Text, nullable=True)
    thumbnail_url: Mapped[str | None] = mapped_column(db.String(255), nullable=True)
    duration: Mapped[int | None] = mapped_column(nullable=True)  # Duration in seconds
    channel_name: Mapped[str | None] = mapped_column(db.String(150), nullable=True)

    views_on_platform: Mapped[int] = mapped_column(default=0)
    likes_on_platform: Mapped[int] = mapped_column(default=0)
    added_to_platform_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    last_viewed_at: Mapped[datetime | None] = mapped_column(nullable=True)

    # --- Foreign Keys ---
    added_by_user_id: Mapped[int | None] = mapped_column(ForeignKey('users.id'), nullable=True)

    # --- Relationships ---
    # A video is uploaded by one and only one user. (1,1)
    uploader: Mapped["User"] = relationship(back_populates="uploaded_videos")
    
    # A video can have zero or more transcription segments. (0,n)
    transcription_segments: Mapped[List["TranscriptionSegment"]] = relationship(
        back_populates="video", cascade="all, delete-orphan"
    )
    # A video can have zero or more geo-points. (0,n)
    geo_points: Mapped[List["GeoPoint"]] = relationship(
        back_populates="video", cascade="all, delete-orphan"
    )
    # A video can have zero or more view logs. (0,n)
    view_logs: Mapped[List["VideoViewLog"]] = relationship(
        back_populates="video", cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f'<Video {self.title} ({self.youtube_id})>'