# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:
    def __init__(self, root: Optional[TreeNode]):
        self.gen = self.dfs(root)
        self.next_val = next(self.gen, None)
    
    def dfs(self, node):
        if not node:
            return None
        yield from self.dfs(node.left)
        yield node.val
        yield from self.dfs(node.right)
        
    def next(self) -> int:
        val = self.next_val
        self.next_val = next(self.gen, None)
        return val

        
    def hasNext(self) -> bool:
        return self.next_val != None
        


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()