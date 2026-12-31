# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def dfs(i, j):
            if not i and not j:
                return True
            elif i and j:
                return i.val == j.val and dfs(i.left, j.left) and dfs(i.right, j.right)
            else:
                return False
        
        return dfs(p, q)
        