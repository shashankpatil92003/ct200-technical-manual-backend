from app.database.database import SessionLocal
from app.models.db_models import Document, NodeDB

from app.versioning.version_matcher import VersionMatcher


class VersionService:

    def __init__(self):

        self.db = SessionLocal()

        self.matcher = VersionMatcher()

    def create_version(self, root):

        document = Document(
            name=root.title,
            version=2
        )

        self.db.add(document)

        self.db.commit()

        self.db.refresh(document)

        old_nodes = self.db.query(NodeDB).filter(
            NodeDB.document_id == 1
        ).all()

        self.compare(root, old_nodes, document.id)

        self.db.commit()

    def compare(self, node, old_nodes, document_id):

        if node.id != "root":

            changed = True

            for old in old_nodes:

                if self.matcher.same(old, node):

                    old_hash = old.content_hash

                    new_hash = self.matcher.hash(
                        node.title,
                        node.body
                    )

                    changed = old_hash != new_hash

                    break

            db_node = NodeDB(
                id=node.id,
                title=node.title,
                body=node.body,
                level=node.level,
                page=node.page,
                parent_id=node.parent_id,
                document_id=document_id,
                content_hash=self.matcher.hash(
                    node.title,
                    node.body
                ),
            )

            db_node.changed = changed if hasattr(db_node, "changed") else None

            self.db.add(db_node)

        for child in node.children:
            self.compare(child, old_nodes, document_id)