from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.db_models import TestCase

router = APIRouter()


@router.get("/testcases/node/{section}")
def get_by_node(section: str):

    db: Session = SessionLocal()

    try:
        tests = (
            db.query(TestCase)
            .filter(TestCase.section_number == section)
            .all()
        )

        if not tests:
            return {"message": "No test cases found."}

        return tests

    finally:
        db.close()


@router.get("/testcases/version/{version}")
def get_by_version(version: int):

    db: Session = SessionLocal()

    try:
        tests = (
            db.query(TestCase)
            .filter(TestCase.version == version)
            .all()
        )

        if not tests:
            return {"message": "No test cases found."}

        return tests

    finally:
        db.close()