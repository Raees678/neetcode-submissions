# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        max_level = -1
        levels = defaultdict(list)
        
        def dfs(node, level):
            nonlocal max_level
            if not node:
                return

            levels[level].append(node.val)
            max_level = max(max_level, level)
            dfs(node.left, level + 1)
            dfs(node.right, level + 1)
        
        dfs(root, 0)

        res = []
        for i in range(max_level+1):
            res.append(levels[i])
        
        return res


        