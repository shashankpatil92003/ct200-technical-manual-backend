from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.db_models import Selection, Document, Node

router = APIRouter()

@router.post("/selection/{version}/{section}")
def create_selection(version: int, section: str):

    db: Session = SessionLocal()

    document = (
        db.query(Document)
        .filter(Document.version == version)
        .first()
    )

    node = (
        db.query(Node)
        .filter(
            Node.document_id == document.id,
            Node.section_number == section
        )
        .first()
    )

    selection = Selection(
        version=version,
        section_number=section,
        title=node.title,
    )

    db.add(selection)
    db.commit()

    return {
        "message": "Selection Stored"
    }

@router.get("/selection")
def get_selection():

    db = SessionLocal()

    return db.query(Selection).all()