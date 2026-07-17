from pydantic import BaseModel
from pydantic import BaseModel

class SelectionRequest(BaseModel):
    selection_name: str
    version: int
    sections: list[str]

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