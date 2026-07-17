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

@router.get("/node/{node_id}")
def get_node(node_id: str):

    db: Session = SessionLocal()

    try:

        node = (
            db.query(Node)
            .filter(Node.id == node_id)
            .first()
        )

        if not node:
            raise HTTPException(404, "Node not found")

        children = (
            db.query(Node)
            .filter(Node.parent_id == node.id)
            .all()
        )

        return {
            "id": node.id,
            "section_number": node.section_number,
            "title": node.title,
            "body": node.body,
            "page": node.page,
            "level": node.level,
            "content_hash": node.content_hash,
            "children": [
                {
                    "id": child.id,
                    "section_number": child.section_number,
                    "title": child.title,
                }
                for child in children
            ]
        }

    finally:
        db.close()

@router.get("/section/{section}/diff")
def section_diff(section: str):

    db = SessionLocal()

    try:

        v1 = (
            db.query(Document)
            .filter(Document.version == 1)
            .first()
        )

        v2 = (
            db.query(Document)
            .filter(Document.version == 2)
            .first()
        )

        if not v1 or not v2:
            raise HTTPException(404, "Both document versions must exist.")

        old = (
            db.query(Node)
            .filter(
                Node.document_id == v1.id,
                Node.section_number == section
            )
            .first()
        )

        new = (
            db.query(Node)
            .filter(
                Node.document_id == v2.id,
                Node.section_number == section
            )
            .first()
        )

        if not old and new:
            return {
                "changed": True,
                "status": "ADDED",
                "summary": "Section added in version 2."
            }

        if old and not new:
            return {
                "changed": True,
                "status": "REMOVED",
                "summary": "Section removed in version 2."
            }

        if not old and not new:
            raise HTTPException(404, "Section not found.")

        if old.content_hash == new.content_hash:
            return {
                "changed": False,
                "status": "UNCHANGED",
                "summary": "No changes detected."
            }

        return {
            "changed": True,
            "status": "MODIFIED",
            "summary": "Section content changed.",
            "old_hash": old.content_hash,
            "new_hash": new.content_hash
        }

    finally:
        db.close()