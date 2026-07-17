from app.database.database import SessionLocal
from app.models.db_models import TestCase
from app.versioning.diff_engine import DiffEngine


class StalenessChecker:

    def __init__(self):
        self.db = SessionLocal()

    def update(self):

        diff = DiffEngine().compare_versions(1, 2)

        changed_sections = {
            item["section"]
            for item in diff
            if item["status"] != "UNCHANGED"
        }

        testcases = self.db.query(TestCase).all()

        updated = 0

        for tc in testcases:

            if tc.section_number in changed_sections:
                tc.stale = 1
                updated += 1

        self.db.commit()

        return {
            "updated": updated,
            "changed_sections": list(changed_sections)
        }