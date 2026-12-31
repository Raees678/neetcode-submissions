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
        res = True
        
        def dfs(node):
            nonlocal res
            l = 1 + dfs(node.left) if node.left else 0
            r = 1 + dfs(node.right) if node.right else 0
            if abs(l - r) > 1:
                res = False

            return max(l, r)
        
        dfs(root)
        return res
            