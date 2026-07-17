from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.db_models import Selection, Document, Node
from app.models.schemas import SelectionRequest

router = APIRouter()


@router.post("/selection")
def create_selection(request: SelectionRequest):

    db: Session = SessionLocal()

    try:

        document = (
            db.query(Document)
            .filter(Document.version == request.version)
            .first()
        )

        if not document:
            raise HTTPException(404, "Document version not found")

        stored = []

        for section in request.sections:

            node = (
                db.query(Node)
                .filter(
                    Node.document_id == document.id,
                    Node.section_number == section
                )
                .first()
            )

            if not node:
                continue

            selection = Selection(
                selection_name=request.selection_name,
                version=request.version,
                node_id=node.id,
                section_number=node.section_number,
                title=node.title,
            )

            db.add(selection)

            stored.append(section)

        db.commit()

        return {
            "selection_name": request.selection_name,
            "stored_sections": stored
        }

    finally:
        db.close()


@router.get("/selection/{selection_name}")
def get_selection(selection_name: str):

    db = SessionLocal()

    try:

        rows = (
            db.query(Selection)
            .filter(Selection.selection_name == selection_name)
            .all()
        )

        if not rows:
            raise HTTPException(404, "Selection not found")

        return rows

    finally:
        db.close()