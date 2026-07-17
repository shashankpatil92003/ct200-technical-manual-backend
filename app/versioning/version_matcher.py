import hashlib

from rapidfuzz import fuzz


class VersionMatcher:

    def hash(self, title, body):

        return hashlib.sha256(
            (title + body).encode()
        ).hexdigest()

    def same(self, old_node, new_node):

        title_score = fuzz.ratio(
            old_node.title,
            new_node.title
        )

        if title_score < 90:
            return False

        return True