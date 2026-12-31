# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        res = 1 + self.maxDepth(root.left)
        res2 = 1 + self.maxDepth(root.right)
        if res > res2:
            return res
        else:
            return res2
        
        