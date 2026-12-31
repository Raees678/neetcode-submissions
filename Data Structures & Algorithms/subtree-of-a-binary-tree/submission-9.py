# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def match(i, j):
            if not i and not j:
                return True
            elif i and j and i.val == j.val:
                return match(i.left, j.left) and match(i.right, j.right)
            else:
                return False

        def pick(i):
            if match(i, subRoot):
                return True
            elif i:
                return pick(i.left) or pick(i.right)
            else:
                return False

        return pick(root)

