# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        def dfs(node):
            nonlocal count, k
            if not node:
                return
            
            val_found = dfs(node.left)
            if val_found is not None:
                return val_found

            count += 1
            if count == k:
                return node.val
            
            val_found = dfs(node.right)
            if val_found is not None:
                return val_found

            return None
        
        return dfs(root)
        