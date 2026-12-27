# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        leader = deleted = head
        for i in range(n):
            leader = leader.next
        
        while leader:
            deleted = deleted.next
            leader = leader.next
        
        sentinel = ListNode()
        sentinel.next = head

        curr = sentinel
        while curr:
            if curr.next == deleted:
                curr.next = curr.next.next
                deleted.next = None
                break
            curr = curr.next
        
        return sentinel.next
        