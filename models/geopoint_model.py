# SPOTQINGVIDEO/models/geopoint_model.py
from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING

from extensions import db
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey

# This check avoids circular imports while still allowing type hinting
if TYPE_CHECKING:
    from .user_model import User
    from .video_model import Video

class GeoPoint(db.Model):
    __tablename__ = 'geo_points'

    id: Mapped[int] = mapped_column(primary_key=True)
    latitude: Mapped[float] = mapped_column(nullable=False)
    longitude: Mapped[float] = mapped_column(nullable=False)
    start_time: Mapped[float] = mapped_column(nullable=False)
    end_time: Mapped[float] = mapped_column(nullable=False)
    description: Mapped[str | None] = mapped_column(db.Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)

    # --- Foreign Keys ---
    video_id: Mapped[int] = mapped_column(ForeignKey('videos.id'), nullable=False)
    created_by_user_id: Mapped[int | None] = mapped_column(ForeignKey('users.id'), nullable=True)

    # --- Relationships ---
    # A geo-point belongs to one and only one video. (1,1)
    video: Mapped["Video"] = relationship(back_populates="geo_points")
    # A geo-point is created by one and only one user. (1,1)
    creator: Mapped["User"] = relationship(back_populates="created_geo_points")

    def __repr__(self):
        return f'<GeoPoint {self.id} for Video {self.video_id}>'