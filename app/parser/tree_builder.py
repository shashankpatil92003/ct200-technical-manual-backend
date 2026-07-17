import re
import uuid

from app.parser.models import TreeNode, BlockType

def get_section_number(title: str):

    match = re.match(r"^(\d+(?:\.\d+)*)", title)

    if match:
        return match.group(1)

    return None

class TreeBuilder:

    def __init__(self):
        self.root = TreeNode(
            id="root",
            section_number=None,
            title="",
            level=0
        )

    def _level(self, heading):

        number = re.match(r"^(\d+(?:\.\d+)*)", heading)

        if not number:
            return 1

        return number.group(1).count(".") + 1

    def build(self, blocks):

        stack = [self.root]

        current = None

        title = []

        for block in blocks:

            if block.block_type == BlockType.TITLE:
                title.append(block.text)
                continue

            if block.block_type == BlockType.HEADING:

                node = TreeNode(
                    id=str(uuid.uuid4()),
                    section_number=get_section_number(block.text),
                    title=block.text,
                    level=self._level(block.text),
                    page=block.page,
                )

                while stack[-1].level >= node.level:
                    stack.pop()

                stack[-1].children.append(node)

                node.parent = stack[-1]

                stack.append(node)

                current = node

            else:

                if current:

                    if current.body:
                        current.body += "\n"

                    current.body += block.text

        self.root.title = " ".join(title)

        return self.root
    


    
    