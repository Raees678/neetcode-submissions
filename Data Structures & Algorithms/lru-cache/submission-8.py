class Node:
    def __init__(self, key, val, next = None, prev = None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev
        
class LRUCache:
    def __init__(self, capacity: int):
        self.d = {}
        self.size = 0
        self.capacity = capacity
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        node = self.d.get(key)
        if node:
            prev = node.prev
            next = node.next

            prev.next = next
            next.prev = prev

            last = self.tail.prev
            last.next = node
            node.prev = last
            self.tail.prev = node
            node.next = self.tail

            return node.val
        else:
            return -1
        
    def put(self, key: int, value: int) -> None:
        if key in self.d:
            self.d[key].val = value
            self.get(key)
            return

        node = Node(key, value)
        # insert to end of list
        last = self.tail.prev

        last.next = node
        node.prev = last
        self.tail.prev = node
        node.next = self.tail

        self.d[key] = node
        
        # inc capacity
        self.size += 1
        if self.size <= self.capacity:
            return
        
        # if exceeding capacity pop from front of list
        first = self.head.next
        if first:
            self.head.next = first.next
            first.prev = None
            first.next.prev = self.head
            first.next = None

            self.d.pop(first.key)

        

        
