"""
# Definition for a Node.
class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
"""

class Solution:
    def treeToDoublyList(self, root: 'Optional[Node]') -> 'Optional[Node]':
        head = tail = None
        def dfs(node):
            nonlocal head, tail
            if not node:
                return

            dfs(node.left)
            if head is None and tail is None:
                head = tail = node
            else:
                tail.right = node
                node.left = tail
                tail = node

            dfs(node.right)

        dfs(root)
        if head and tail:
            head.left = tail
            tail.right = head
        return head