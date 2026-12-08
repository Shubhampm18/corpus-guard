from typing import TYPE_CHECKING
from pgvector.sqlalchemy import Vector
from sqlalchemy import ForeignKey, Index, Integer, String, Text
from sqlalchemy.dialects.postgresql import TSVECTOR
from sqlalchemy.orm import Mapped, mapped_column, relationship
 
from corpusguard.models.base import Base, TimestampMixin

if TYPE_CHECKING:
    from corpusguard.models.document import DocumentVersion

EMBED_DIM = 1024

class Clause(TimestampMixin, Base):
    __tablename__="clauses"
    __table_args__=(Index("ix_clauses_text_hash", "text_hash"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    version_id: Mapped[int] = mapped_column(
        ForeignKey("document_versions.id", ondelete="CASCADE"), nullable=False, index=True
    )
    ordinal: Mapped[int] = mapped_column(Integer,nullable=False)
    section_path: Mapped[str | None] = mapped_column(String(500))
    page: Mapped[str] =  mapped_column(Integer)
    text: Mapped[str] = mapped_column(Text,nullable=False)
    token_count: Mapped[str] = mapped_column(Integer, nullable=False,default=0)
    text_hash: Mapped[str] = mapped_column(String(64),nullable=False)
    embedding: Mapped[list[float] | None] = mapped_column(Vector(EMBED_DIM))
    tsv: Mapped[str | None] = mapped_column(TSVECTOR)
    
    version: Mapped["DocumentVersion"] = relationship(back_populates="clauses")