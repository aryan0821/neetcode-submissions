# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def check(cur, minVal, maxVal):
            if cur.val >= maxVal or cur.val <= minVal:
                return False
            left_check = True
            right_check = True
            if cur.left:
                left_check = check(cur.left, minVal, cur.val)
            if cur.right:
                right_check = check(cur.right, cur.val, maxVal)
            return left_check and right_check
        return check(root, float("-inf"), float("inf"))
        