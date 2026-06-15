# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        
        res = [[root.val]]

        def helper(root, count):
            nonlocal res
            if root:
                if len(res) <= count:
                    res.append([])
                res[count].append(root.val)
                helper(root.left, count + 1)
                helper(root.right, count + 1)

        helper(root.left, 1)
        helper(root.right, 1)
        return res

        