# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        left = self.helper(root.left)
        right = self.helper(root.right)
        if abs(left - right) < 2:
            return True and self.isBalanced(root.left) and self.isBalanced(root.right)
        return False

    def helper(self, root):
        if root is None:
            return 0
        else:
            return 1 + max(self.helper(root.left), self.helper(root.right))

        