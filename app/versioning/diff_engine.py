from app.database.database import SessionLocal
from app.models.db_models import Document, Node


class DiffEngine:

    def __init__(self):
        self.db = SessionLocal()

    def compare_versions(self, old_version: int, new_version: int):

        old_doc = (
            self.db.query(Document)
            .filter(Document.version == old_version)
            .first()
        )

        new_doc = (
            self.db.query(Document)
            .filter(Document.version == new_version)
            .first()
        )

        if not old_doc or not new_doc:
            raise Exception("Document version not found.")

        old_nodes = (
            self.db.query(Node)
            .filter(Node.document_id == old_doc.id)
            .all()
        )

        new_nodes = (
            self.db.query(Node)
            .filter(Node.document_id == new_doc.id)
            .all()
        )

        old_map = {
            node.section_number: node
            for node in old_nodes
        }

        new_map = {
            node.section_number: node
            for node in new_nodes
        }

        diff = []

        all_sections = sorted(
            set(old_map.keys()) | set(new_map.keys())
        )

        for section in all_sections:

            if section not in old_map:

                diff.append({
                    "section": section,
                    "status": "ADDED"
                })

                continue

            if section not in new_map:

                diff.append({
                    "section": section,
                    "status": "REMOVED"
                })

                continue

            if (
                old_map[section].content_hash
                ==
                new_map[section].content_hash
            ):

                status = "UNCHANGED"

            else:

                status = "MODIFIED"

            diff.append({
                "section": section,
                "status": status
            })

        return diff