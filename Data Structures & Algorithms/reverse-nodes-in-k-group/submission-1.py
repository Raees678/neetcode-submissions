# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        sentinel = ListNode()
        sentinel.next = curr = head

        prev_group_tail = sentinel
        reversed_group_tail = reversed_group_head = None
        
        while True:
            check = curr
            for i in range(k):
                if not check:
                    return sentinel.next
                check = check.next

            for i in range(k):
                if i == 0:
                    reversed_group_tail = curr
                curr_next = curr.next
                curr.next = reversed_group_head
                reversed_group_head = curr
                curr = curr_next
            
            prev_group_tail.next = reversed_group_head
            reversed_group_tail.next = curr
            prev_group_tail = reversed_group_tail
        





        