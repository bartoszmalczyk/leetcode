# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        max_height = 0 
        def dfs(node, height):
            nonlocal max_height
            if not node:
                return
            max_height = max(height,max_height)
            dfs(node.left, height + 1)
            dfs(node.right, height + 1)
        dfs(root, 1)
        return max_height