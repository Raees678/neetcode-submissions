# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0
        def dfs(node, depth):
            nonlocal res
            l = 1 + dfs(node.left, depth + 1) if node.left else 0
            r = 1 + dfs(node.right, depth + 1) if node.right else 0
            res = max(l + r, res)
            return max(l, r)
        
        dfs(root, 0)
        return res
        