# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        p_path = []
        q_path = []
        
        def dfs_search(node, t, path):
            if not node:
                return

            path.append(node)
            if node.val == t.val:
                return
            else:
                if node.val > t.val:
                    dfs_search(node.left, t, path)
                else:
                    dfs_search(node.right, t, path)
        
        dfs_search(root, p, p_path)
        dfs_search(root, q, q_path)
        

        res = -1
        for i in range(min(len(p_path), len(q_path))):
            if p_path[i].val == q_path[i].val:
                res = p_path[i]
            else:
                break
        
        return res



                