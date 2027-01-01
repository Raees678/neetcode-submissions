# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = 0
        
        def dfs(node, max_so_far):
            nonlocal res
            if not node:
                return

            if node.val >= max_so_far:
                res += 1
            next_max = max(node.val, max_so_far)
            
            dfs(node.left, next_max)
            dfs(node.right, next_max)
        
        dfs(root, float("-inf"))
        return res

