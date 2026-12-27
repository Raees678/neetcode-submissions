# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# 0 1 2 3 -> 0 3 1 2
# 0 1 2 -> 0 2 1
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head
        
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        # separate l1 and l2
        l1 = head
        l2 = slow.next
        slow.next = None

        # reverse l2
        l2_rev = None
        while l2:
            next_l2 = l2.next
            l2.next = l2_rev
            l2_rev = l2
            l2 = next_l2
        
        # zip l1 and l2_rev
        while l1 and l2_rev:
            next_l1 = l1.next
            l1.next = l2_rev
            l2_rev = l2_rev.next
            l1.next.next = next_l1
            l1 = next_l1
                
