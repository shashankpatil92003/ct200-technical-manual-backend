from pydantic import BaseModel


class NodeSchema(BaseModel):

    id: str

    title: str

    body: str

    level: int

    page: int

    parent_id: str | None

    content_hash: str

    class Config:
        from_attributes = True