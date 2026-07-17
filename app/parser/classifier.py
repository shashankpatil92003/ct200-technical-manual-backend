import re

from app.parser.models import BlockType, TextBlock


class BlockClassifier:

    @staticmethod
    def classify(block: TextBlock) -> BlockType:

        text = block.text.strip()

        # Document title
        if block.page == 1 and block.size >= 18:
            return BlockType.TITLE

        # Section headings (ignore numbered list items)
        if (
            re.match(r"^\d+(\.\d+)*\.?\s+[A-Za-z]", text)
            and ":" not in text
        ):
            return BlockType.HEADING

        # Table rows
        if block.size < 10:
            return BlockType.TABLE

        return BlockType.PARAGRAPH