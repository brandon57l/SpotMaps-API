# SPOTQINGVIDEO/models/translation_model.py
from __future__ import annotations
from typing import TYPE_CHECKING

from extensions import db
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, UniqueConstraint

# This check avoids circular imports while still allowing type hinting
if TYPE_CHECKING:
    from .transcription_model import TranscriptionSegment

class Translation(db.Model):
    __tablename__ = 'translations'
    # A segment can only have one translation per language.
    __table_args__ = (
        UniqueConstraint('segment_id', 'language_code', name='uq_segment_language'),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    language_code: Mapped[str] = mapped_column(db.String(10), nullable=False)
    text: Mapped[str] = mapped_column(db.Text, nullable=False)

    # --- Foreign Keys ---
    segment_id: Mapped[int] = mapped_column(ForeignKey('transcription_segments.id'), nullable=False)

    # --- Relationships ---
    # A translation belongs to one and only one transcription segment. (1,1)
    segment: Mapped["TranscriptionSegment"] = relationship(back_populates="translations")

    def __repr__(self):
        return f'<Translation {self.id} ({self.language_code}) for Segment {self.segment_id}>'