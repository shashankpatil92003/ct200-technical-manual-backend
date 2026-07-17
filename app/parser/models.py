from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional


class BlockType(Enum):
    TITLE = "TITLE"
    HEADING = "HEADING"
    PARAGRAPH = "PARAGRAPH"
    TABLE = "TABLE"


@dataclass
class TextBlock:
    text: str
    page: int
    font: str
    size: float
    bbox: tuple
    block_type: Optional[BlockType] = None


@dataclass
class TreeNode:
    id: str
    section_number: Optional[str]
    title: str
    level: int

    body: str = ""
    page: int = 0

    parent: Optional["TreeNode"] = None
    children: List["TreeNode"] = field(default_factory=list)