from fastapi import APIRouter
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.database.database import SessionLocal
from app.models.db_models import Node

router = APIRouter()


@router.get("/search")
def search(q: str):

    db: Session = SessionLocal()

    try:

        results = (
            db.query(Node)
            .filter(
                or_(
                    Node.title.ilike(f"%{q}%"),
                    Node.body.ilike(f"%{q}%")
                )
            )
            .all()
        )

        if not results:
            return {"message": "No matching sections found."}

        return results

    finally:
        db.close()