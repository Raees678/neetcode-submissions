# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def dfs_search(node):
            if p.val < node.val and q.val < node.val:
                return dfs_search(node.left)
            elif p.val > node.val and q.val > node.val:
                return dfs_search(node.right)
            else:
                return node
        
        return dfs_search(root)
            

                



                