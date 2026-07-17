import sys

from app.parser.extractor import PDFExtractor
from app.parser.classifier import BlockClassifier
from app.parser.tree_builder import TreeBuilder
from app.parser.tree_printer import print_tree
from app.services.tree_storage import TreeStorage


def main():

    if len(sys.argv) != 3:
        print("Usage:")
        print("python -m app.parser.parser <pdf_path> <version>")
        return

    pdf_path = sys.argv[1]
    version = int(sys.argv[2])

    extractor = PDFExtractor(pdf_path)

    blocks = extractor.extract()

    for block in blocks:
        block.block_type = BlockClassifier.classify(block)

    tree = TreeBuilder().build(blocks)

    print_tree(tree)

    TreeStorage().save(
        tree=tree,
        version=version,
        filename=pdf_path.split("/")[-1].split("\\")[-1],
    )

    print("\nDocument ingested successfully!")


if __name__ == "__main__":
    main()