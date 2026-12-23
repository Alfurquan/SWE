from typing import List, Tuple

class Node:
    def __init__(self, val: str):
        self.val = val
        self.children: List['Node'] = []

class LowestCommonAncestor:
    def find_lca(self, root: Node | None, service_a: str, service_b: str) -> Node | None:
        result = self.find_lca_util(root, service_a, service_b)

        return result[0] if result[1] and result[2] else None

    def find_lca_util(self, root: Node| None, service_a: str, service_b: str) -> Tuple[Node| None, bool, bool]:
        if root is None:
            return (None, False, False)

        if root.val == service_a:
            return (root, True, False)

        if root.val == service_b:
            return (root, False, True)
        
        count = 0

        for child in root.children:
            curr = self.find_lca(child, service_a, service_b)

            if curr[0]:
                count += 1

        return (root, True, True) if count == 2 else None