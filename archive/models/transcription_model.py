# SPOTQINGVIDEO/models/transcription_model.py
from __future__ import annotations
from typing import TYPE_CHECKING, List

from extensions import db
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey

# This check avoids circular imports while still allowing type hinting
if TYPE_CHECKING:
    from .video_model import Video
    from .translation_model import Translation

class TranscriptionSegment(db.Model):
    __tablename__ = 'transcription_segments'

    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column(db.Text, nullable=False)
    start_time: Mapped[float] = mapped_column(nullable=False)
    end_time: Mapped[float] = mapped_column(nullable=False)

    # --- Foreign Keys ---
    video_id: Mapped[int] = mapped_column(ForeignKey('videos.id'), nullable=False)

    # --- Relationships ---
    # A transcription segment belongs to one and only one video. (1,1)
    video: Mapped["Video"] = relationship(back_populates="transcription_segments")
    # A transcription segment can have zero or more translations. (0,n)
    translations: Mapped[List["Translation"]] = relationship(
        back_populates="segment", cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f'<TranscriptionSegment {self.id} for Video {self.video_id}>'