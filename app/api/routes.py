from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.db_models import Document, Node
from app.versioning.diff_engine import DiffEngine

router = APIRouter()


@router.get("/documents")
def get_documents():
    db: Session = SessionLocal()

    docs = db.query(Document).all()

    return docs


@router.get("/documents/{version}/sections")
def get_sections(version: int):

    db: Session = SessionLocal()

    document = (
        db.query(Document)
        .filter(Document.version == version)
        .first()
    )

    if not document:
        raise HTTPException(status_code=404, detail="Version not found")

    nodes = (
        db.query(Node)
        .filter(Node.document_id == document.id)
        .all()
    )

    return nodes


@router.get("/section/{section_number}")
def get_section(section_number: str):

    db: Session = SessionLocal()

    node = (
        db.query(Node)
        .filter(Node.section_number == section_number)
        .order_by(Node.document_id.desc())
        .first()
    )

    if not node:
        raise HTTPException(status_code=404, detail="Section not found")

    return node


@router.get("/diff")
def diff():

    return DiffEngine().compare_versions(1, 2)