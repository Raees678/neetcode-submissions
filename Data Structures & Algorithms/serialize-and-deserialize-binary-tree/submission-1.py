# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        def rec(node):
            if not node:
                res.append("None")
                return
            res.append(str(node.val))
            rec(node.left)
            rec(node.right)
        
        rec(root)
        return ",".join(res)


        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        i = 0
        data = data.split(",")

        def rec():
            nonlocal i
            if i >= len(data) or data[i] == "None":
                i += 1
                return None
            node = TreeNode(int(data[i]))
            i += 1
            
            node.left = rec()
            node.right = rec()
            return node
        
        return rec()
        

            
