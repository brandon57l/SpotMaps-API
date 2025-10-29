# SPOTQINGVIDEO/models/user_model.py
from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, List

from extensions import db
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.orm import Mapped, mapped_column, relationship

# This check avoids circular imports while still allowing type hinting
if TYPE_CHECKING:
    from .video_model import Video
    from .geopoint_model import GeoPoint
    from .log_models import VideoViewLog, UserInteractionLog

class User(db.Model):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(db.String(80), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(db.String(120), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(db.String(256), nullable=True)
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    last_login_at: Mapped[datetime | None] = mapped_column(nullable=True)
    is_admin: Mapped[bool] = mapped_column(default=False)

    # --- Relationships ---
    # A user can upload zero or more videos. (0,n)
    uploaded_videos: Mapped[List["Video"]] = relationship(
        back_populates="uploader", cascade="all, delete-orphan"
    )
    # A user can create zero or more geo-points. (0,n)
    created_geo_points: Mapped[List["GeoPoint"]] = relationship(
        back_populates="creator", cascade="all, delete-orphan"
    )
    # A user can have zero or more view logs. (0,n)
    view_logs: Mapped[List["VideoViewLog"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )
    # A user can have zero or more interaction logs. (0,n)
    interaction_logs: Mapped[List["UserInteractionLog"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )

    def set_password(self, password: str):
        """Creates a secure hash of the password."""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        """Checks if the provided password matches the hash."""
        if not self.password_hash:
            return False
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'