import re
import uuid

from app.parser.models import Node, BlockType


def get_heading_level(text: str):

    match = re.match(r"^(\d+(?:\.\d+)*)", text)

    if not match:
        return None

    return match.group(1).count(".") + 1


class HierarchyBuilder:

    def build(self, blocks):

        root = Node(
            id="root",
            title="Document",
            level=0,
        )

        stack = [root]

        current_node = None

        for block in blocks:

            if block.block_type == BlockType.DOCUMENT_TITLE:
                root.title = block.text
                continue

            if block.block_type == BlockType.HEADING:

                level = get_heading_level(block.text)

                node = Node(
                    id=str(uuid.uuid4()),
                    title=block.text,
                    level=level,
                    page=block.page,
                )

                while stack and stack[-1].level >= level:
                    stack.pop()

                parent = stack[-1]

                node.parent_id = parent.id

                parent.children.append(node)

                stack.append(node)

                current_node = node

            elif block.block_type == BlockType.BODY:

                if current_node:

                    if current_node.body:
                        current_node.body += "\n"

                    current_node.body += block.text

        return root