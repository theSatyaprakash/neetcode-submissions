# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx = {v: i for i, v in enumerate(inorder)}  # +1 line
        self.pre = 0                                 # +1 line

        def build(l, r):
            if l > r:
                return None
            root = TreeNode(preorder[self.pre])
            self.pre += 1
            mid = idx[root.val]                      # swapped inorder.index(...)
            root.left = build(l, mid - 1)
            root.right = build(mid + 1, r)
            return root

        return build(0, len(inorder) - 1)