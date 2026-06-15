# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        res = 0
        def makePath(cur, path_max):
            nonlocal res
            if cur.val >= path_max:
                res += 1
                path_max = cur.val
            if cur.left:
                makePath(cur.left, path_max)
            if cur.right:
                makePath(cur.right, path_max)
        makePath(root, float("-inf"))
        return res