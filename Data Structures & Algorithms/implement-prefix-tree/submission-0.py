class Node:
    def __init__(self, char):
        self.char = char
        self.next = {}

class PrefixTree:

    def __init__(self):
        self.root = Node("")
        

    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.next:
                curr.next[c] = Node(c)

            curr = curr.next[c]
        curr.next[""] = Node("")


    def search(self, word: str) -> bool:
        curr = self.root
        for c in word:
            if c in curr.next:
                curr = curr.next[c]
            else:
                return False
        
        return "" in curr.next

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for c in prefix:
            if c in curr.next:
                curr = curr.next[c]
            else:
                return False
        
        return True

        
        