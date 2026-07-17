from app.parser.models import TreeNode


def print_tree(node: TreeNode, depth=0):

    print("    " * depth + node.title)

    for child in node.children:
        print_tree(child, depth + 1)