# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_indices = {}
        for idx, val in enumerate(inorder):
            inorder_indices[val] = idx

        def dfs(preorder_l, inorder_l, inorder_r):
            if inorder_r - inorder_l < 0:
                return None

            if inorder_r - inorder_l == 0:
                return TreeNode(inorder[inorder_l])

            val = preorder[preorder_l]
            index = inorder_indices[val]

            node = TreeNode(val)
            node.left = dfs(preorder_l + 1, inorder_l, index - 1)
            node.right = dfs(preorder_l + index - inorder_l + 1, index + 1, inorder_r)

            return node
        
        tree = dfs(0, 0, len(inorder) - 1)
        return tree