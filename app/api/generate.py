from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.db_models import Node, Document
from app.llm.gemini import generate_test_cases

router = APIRouter()


@router.post("/generate/{version}/{section}")
def generate(version: int, section: str):

    db: Session = SessionLocal()

    document = (
        db.query(Document)
        .filter(Document.version == version)
        .first()
    )

    if not document:
        return {"error": "Document version not found"}

    node = (
        db.query(Node)
        .filter(
            Node.document_id == document.id,
            Node.section_number == section
        )
        .first()
    )

    if not node:
        return {"error": "Section not found"}

    tests = generate_test_cases(node.body)

    from app.services.testcase_service import TestCaseService

    TestCaseService().save(
        version=version,
        section=section,
        title=node.title,
        generated=tests
    )

    return tests