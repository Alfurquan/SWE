from typing import List

class TreeNode:
    def __init__(self, val: int):
        self.val = val
        self.left = None
        self.right = None

    def is_leaf(self) -> bool:
        return self.left is None and self.right is None

class BoundaryTraversal:
    def get_boundary_nodes(self, root: TreeNode | None) -> List[int]:
        if not root:
            return []

        if root.is_leaf():
            return [root.val]

        result: List[int] = []
        result.append(root.val)

        self.collect_left_boundary(root.left, result)
        self.collect_leaves(root, result)
        self.collect_right_boundary(root.right, result)

        return result

    def collect_left_boundary(self, root: TreeNode | None, result: List[int]):
        if not root or root.is_leaf():
            return

        result.append(root.val)

        if root.left:
            self.collect_left_boundary(root.left, result)
        else:
            self.collect_left_boundary(root.right, result)

    def collect_right_boundary(self, root: TreeNode | None, result: List[int]):
        if not root or root.is_leaf():
            return

        if root.right:
            self.collect_right_boundary(root.right, result)
        else:
            self.collect_right_boundary(root.left, result)

        result.append(root.val)

    def collect_leaves(self, root: TreeNode | None, result: List[int]):
        if not root:
            return

        if root.is_leaf():
            result.append(root.val)
            return

        self.collect_leaves(root.left, result)
        self.collect_leaves(root.right, result)