from app.parser.tree_builder import TreeBuilder
from app.parser.models import TextBlock, BlockType


def make_block(text, size, block_type, page=1):
    return TextBlock(
        text=text,
        page=page,
        font="Helvetica",
        size=size,
        bbox=(0, 0, 100, 20),
        block_type=block_type,
    )


def test_duplicate_headings_create_two_nodes():

    blocks = [
        make_block("1 Introduction", 16, BlockType.HEADING),
        make_block("First body", 11, BlockType.PARAGRAPH),

        make_block("1 Introduction", 16, BlockType.HEADING, page=2),
        make_block("Second body", 11, BlockType.PARAGRAPH, page=2),
    ]

    tree = TreeBuilder().build(blocks)

    assert len(tree.children) == 2
    assert tree.children[0].id != tree.children[1].id


def test_parent_child_relationship():

    blocks = [
        make_block("1 Heading", 16, BlockType.HEADING),
        make_block("1.1 Child", 13, BlockType.HEADING),
    ]

    tree = TreeBuilder().build(blocks)

    parent = tree.children[0]

    assert len(parent.children) == 1
    assert parent.children[0].title == "1.1 Child"


def test_body_attached_to_correct_heading():

    blocks = [
        make_block("2 Heading", 16, BlockType.HEADING),
        make_block("Body line one", 11, BlockType.PARAGRAPH),
        make_block("Body line two", 11, BlockType.PARAGRAPH),
    ]

    tree = TreeBuilder().build(blocks)

    assert "Body line one" in tree.children[0].body
    assert "Body line two" in tree.children[0].body