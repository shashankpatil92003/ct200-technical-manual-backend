from sqlalchemy import Column, Integer, String, Text, ForeignKey

from app.database.database import Base


class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True)

    name = Column(String)

    version = Column(Integer)

    filename = Column(String)


class Node(Base):
    __tablename__ = "nodes"

    id = Column(String, primary_key=True)

    section_number = Column(String)

    title = Column(String, nullable=False)

    body = Column(Text)

    level = Column(Integer)

    page = Column(Integer)

    parent_id = Column(String, ForeignKey("nodes.id"), nullable=True)

    document_id = Column(Integer, ForeignKey("documents.id"))

    content_hash = Column(String)

class Selection(Base):
    __tablename__ = "selections"

    id = Column(Integer, primary_key=True, index=True)

    selection_name = Column(String, nullable=False)

    version = Column(Integer, nullable=False)

    node_id = Column(String, ForeignKey("nodes.id"))

    section_number = Column(String)

    title = Column(String)

class TestCase(Base):
    __tablename__ = "testcases"

    id = Column(Integer, primary_key=True, index=True)

    version = Column(Integer)

    section_number = Column(String)

    title = Column(String)

    generated_json = Column(Text)

    created_at = Column(String)

    stale = Column(Integer, default=0)