from app.parser.models import TextBlock


def print_blocks(blocks: list[TextBlock]):

    for block in blocks:

        print("-" * 80)

        print(f"Page : {block.page}")
        print(f"Font : {block.font}")
        print(f"Size : {block.size}")
        print(f"Type : {block.block_type}")
        print(f"Text : {block.text}")