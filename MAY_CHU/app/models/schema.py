# SQLAlchemy ORM khop 1:1 voi DDL o Phan 3 cua
# "Thiet_ke_He_Dieu_Hanh_AI_Project_Audit_System_v0.1.md".
# Phase 0 chi dung file nay de sinh Alembic migration — chua co logic nghiep vu.

import uuid

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    Text,
    UniqueConstraint,
    func,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.db import Base


def uuid_pk() -> Mapped[uuid.UUID]:
    return mapped_column(
        UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()")
    )


class Project(Base):
    __tablename__ = "projects"

    id: Mapped[uuid.UUID] = uuid_pk()
    name: Mapped[str] = mapped_column(Text, nullable=False)
    root_path: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[object] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )


class AICallLog(Base):
    __tablename__ = "ai_call_logs"

    id: Mapped[uuid.UUID] = uuid_pk()
    station: Mapped[str] = mapped_column(Text, nullable=False)
    request_json: Mapped[dict] = mapped_column(JSONB, nullable=False)
    response_json: Mapped[dict | None] = mapped_column(JSONB)
    schema_valid: Mapped[bool | None] = mapped_column(Boolean)
    model_id: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[object] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )


class SourceItem(Base):
    __tablename__ = "source_items"

    id: Mapped[uuid.UUID] = uuid_pk()
    project_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("projects.id"), nullable=False)
    original_path: Mapped[str] = mapped_column(Text, nullable=False)
    original_type: Mapped[str] = mapped_column(Text, nullable=False)
    ingested_at: Mapped[object] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    ingest_source: Mapped[str] = mapped_column(Text, nullable=False)


class Document(Base):
    __tablename__ = "documents"

    id: Mapped[uuid.UUID] = uuid_pk()
    source_item_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("source_items.id"), nullable=False
    )
    project_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("projects.id"), nullable=False)
    source_path: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    title: Mapped[str | None] = mapped_column(Text)


class DocumentVersion(Base):
    __tablename__ = "document_versions"

    id: Mapped[uuid.UUID] = uuid_pk()
    document_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("documents.id"), nullable=False)
    content_hash: Mapped[str] = mapped_column(Text, nullable=False)
    word_count: Mapped[int] = mapped_column(Integer, nullable=False)
    paragraph_count: Mapped[int] = mapped_column(Integer, nullable=False)
    git_commit: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[object] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    is_archive: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("false"))


class Classification(Base):
    __tablename__ = "classifications"
    __table_args__ = (
        CheckConstraint(
            "category IN ('LUAT','DU_LIEU','TRI_THUC','LICH_SU','KHONG_RO')",
            name="ck_classifications_category",
        ),
        CheckConstraint(
            "classified_by IN ('RULE','AI','USER')", name="ck_classifications_classified_by"
        ),
    )

    document_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("documents.id"), primary_key=True
    )
    category: Mapped[str] = mapped_column(Text, nullable=False)
    classified_by: Mapped[str] = mapped_column(Text, nullable=False)
    confidence: Mapped[float | None] = mapped_column(Numeric)
    ai_call_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("ai_call_logs.id"))


class StandardVersion(Base):
    __tablename__ = "standard_versions"
    __table_args__ = (
        CheckConstraint(
            "status IN ('DRAFT','ACCEPTED','SUPERSEDED')", name="ck_standard_versions_status"
        ),
    )

    id: Mapped[uuid.UUID] = uuid_pk()
    version_label: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    status: Mapped[str] = mapped_column(Text, nullable=False)
    source_path: Mapped[str] = mapped_column(Text, nullable=False)
    issued_at: Mapped[object | None] = mapped_column(DateTime(timezone=True))


class Rule(Base):
    __tablename__ = "rules"

    id: Mapped[uuid.UUID] = uuid_pk()
    standard_version_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("standard_versions.id"), nullable=False
    )
    gap_group: Mapped[str] = mapped_column(Text, nullable=False)
    rule_code: Mapped[str] = mapped_column(Text, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)


class MaturityAssignment(Base):
    __tablename__ = "maturity_assignments"
    __table_args__ = (
        CheckConstraint(
            "level IN ('KHOI_TAO','THU_NGHIEM','DA_CHOT','KHONG_XAC_DINH')",
            name="ck_maturity_assignments_level",
        ),
        CheckConstraint(
            "flag IS NULL OR flag IN ('KHONG_DONG_BO')", name="ck_maturity_assignments_flag"
        ),
        CheckConstraint(
            "assigned_by IN ('RULE','AI','USER')", name="ck_maturity_assignments_assigned_by"
        ),
    )

    id: Mapped[uuid.UUID] = uuid_pk()
    document_version_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("document_versions.id"), nullable=False
    )
    level: Mapped[str] = mapped_column(Text, nullable=False)
    flag: Mapped[str | None] = mapped_column(Text)
    item_level_detail: Mapped[dict | None] = mapped_column(JSONB)
    rule_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("rules.id"), nullable=False)
    assigned_by: Mapped[str] = mapped_column(Text, nullable=False)
    ai_call_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("ai_call_logs.id"))


class AuditRun(Base):
    __tablename__ = "audit_runs"
    __table_args__ = (
        CheckConstraint(
            "status IN ('RUNNING','AWAITING_APPROVAL','APPROVED','REJECTED')",
            name="ck_audit_runs_status",
        ),
    )

    id: Mapped[uuid.UUID] = uuid_pk()
    project_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("projects.id"), nullable=False)
    standard_version_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("standard_versions.id"), nullable=False
    )
    started_at: Mapped[object] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    finished_at: Mapped[object | None] = mapped_column(DateTime(timezone=True))
    status: Mapped[str] = mapped_column(Text, nullable=False)


class AuditResult(Base):
    __tablename__ = "audit_results"

    id: Mapped[uuid.UUID] = uuid_pk()
    audit_run_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("audit_runs.id"), nullable=False)
    document_version_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("document_versions.id"), nullable=False
    )
    maturity_assignment_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("maturity_assignments.id")
    )
    notes: Mapped[str | None] = mapped_column(Text)


class ConflictCase(Base):
    __tablename__ = "conflict_cases"

    id: Mapped[uuid.UUID] = uuid_pk()
    phenomenon_type: Mapped[str] = mapped_column(Text, nullable=False)


class Evidence(Base):
    __tablename__ = "evidence"
    __table_args__ = (
        CheckConstraint(
            "recorded_by IN ('RULE','AI','USER')", name="ck_evidence_recorded_by"
        ),
    )

    id: Mapped[str] = mapped_column(Text, primary_key=True)  # 'E013', ... noi tiep Evidence Log
    audit_run_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("audit_runs.id"), nullable=False)
    document_version_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("document_versions.id")
    )
    conflict_case_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("conflict_cases.id"))
    phenomenon: Mapped[str] = mapped_column(Text, nullable=False)
    hypothesis: Mapped[str | None] = mapped_column(Text)
    recorded_by: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[object] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )


class Report(Base):
    __tablename__ = "reports"
    __table_args__ = (
        CheckConstraint(
            "report_type IN ('PROJECT_AUDIT','CROSS_PROJECT')", name="ck_reports_report_type"
        ),
    )

    id: Mapped[uuid.UUID] = uuid_pk()
    audit_run_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("audit_runs.id"))
    report_type: Mapped[str] = mapped_column(Text, nullable=False)
    source_path: Mapped[str] = mapped_column(Text, nullable=False)
    generated_at: Mapped[object] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )


class ApprovalDecision(Base):
    __tablename__ = "approval_decisions"
    __table_args__ = (
        CheckConstraint(
            "target_type IN ('MATURITY_ASSIGNMENT','AUDIT_RESULT','REPORT','STANDARD_VERSION')",
            name="ck_approval_decisions_target_type",
        ),
        CheckConstraint(
            "decision IN ('APPROVE','REJECT','EDIT')", name="ck_approval_decisions_decision"
        ),
    )

    id: Mapped[uuid.UUID] = uuid_pk()
    target_type: Mapped[str] = mapped_column(Text, nullable=False)
    target_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False)
    decision: Mapped[str] = mapped_column(Text, nullable=False)
    decided_by: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("'Nguyen_Thang'"))
    decided_at: Mapped[object] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    note: Mapped[str | None] = mapped_column(Text)
