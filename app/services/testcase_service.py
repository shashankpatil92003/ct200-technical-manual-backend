import json
from datetime import datetime

from app.database.database import SessionLocal
from app.models.db_models import TestCase


class TestCaseService:

    def __init__(self):
        self.db = SessionLocal()

    def save(self, version, section, title, generated):

        testcase = TestCase(
            version=version,
            section_number=section,
            title=title,
            generated_json=json.dumps(generated, indent=2),
            created_at=datetime.now().isoformat(),
            stale=0
        )

        self.db.add(testcase)
        self.db.commit()