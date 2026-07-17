from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.db_models import Selection, Node, TestCase
from app.llm.laguna import generate_test_cases

router = APIRouter()


@router.post("/generate/{selection_name}")
def generate(selection_name: str):

    db: Session = SessionLocal()

    try:

        selections = (
            db.query(Selection)
            .filter(Selection.selection_name == selection_name)
            .all()
        )

        if not selections:
            raise HTTPException(404, "Selection not found")

        context = ""

        for selection in selections:

            node = (
                db.query(Node)
                .filter(Node.id == selection.node_id)
                .first()
            )

            if node:

                context += f"\n\n## {node.title}\n"
                context += node.body

        tests = generate_test_cases(context)

        testcase = TestCase(
            version=selections[0].version,
            section_number="MULTIPLE",
            title=selection_name,
            generated_json=str(tests),
            created_at="",
            stale=0,
        )

        db.add(testcase)
        db.commit()

        return tests

    finally:
        db.close()