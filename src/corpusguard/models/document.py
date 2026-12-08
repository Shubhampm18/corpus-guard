from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import Date, Float, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from corpusguard.models.base import Base, TimestampMixin

if TYPE_CHECKING:
    from corpusguard.models.clause import Clause

class Document(TimestampMixin, Base):
    __tablename__ = "documents"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    department: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    doc_type: Mapped[str] = mapped_column(String(32),nullable=False, default="en")
    language: Mapped[str] = mapped_column(String(8), nullable=False, default="en")
    authority_level: Mapped[str] = mapped_column(String(32),nullable=False, default="canonical")
    source_uri: Mapped[str | None] = mapped_column(String(1000))

    versions: Mapped[list["DocumentVersion"]] = relationship(
        back_populates="document", cascade="all, delete-orphan"
    )


class DocumentVersion(TimestampMixin, Base):
    __tablename__ = "document_versions"
    __table_args__ = (UniqueConstraint("document_id", "version_no", name="uq_version_no"),)
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    document_id: Mapped[int] = mapped_column(
        ForeignKey("documents.id", ondelete="CASCADE"), nullable=False, index=True
    )

    version_no: Mapped[int] =mapped_column(Integer, nullable= False, default=1)
    content_hash:Mapped[str] = mapped_column(String(64), nullable=False)
    effective_date:Mapped[date | None] = mapped_column(Date)
    status:Mapped[str]=mapped_column(String(16),nullable=False,default="draft")
    extraction_quality:Mapped[float | None] = mapped_column(Float)

    document: Mapped[Document] = relationship(back_populates="versions")
    clauses: Mapped[list["Clause"]] = relationship(
        back_populates="version", cascade="all, delete-orphan"
    )