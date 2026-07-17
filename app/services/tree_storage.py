import hashlib

from app.database.database import SessionLocal
from app.models.db_models import Document, Node


class TreeStorage:

    def __init__(self):
        self.db = SessionLocal()

    def save(self, tree, version, filename):

        document = Document(
            name=tree.title,
            version=version,
            filename=filename
        )

        self.db.add(document)
        self.db.commit()
        self.db.refresh(document)

        self._save(tree, document.id)

        self.db.commit()

    def _save(self, node, document_id):

        if node.id != "root":

            db_node = Node(
                id=node.id,
                section_number=node.section_number,
                title=node.title,
                body=node.body,
                level=node.level,
                page=node.page,
                parent_id=node.parent.id if node.parent else None,
                document_id=document_id,
                content_hash=hashlib.sha256(
                    (node.title + node.body).encode()
                ).hexdigest(),
            )

            self.db.add(db_node)

        for child in node.children:
            self._save(child, document_id)