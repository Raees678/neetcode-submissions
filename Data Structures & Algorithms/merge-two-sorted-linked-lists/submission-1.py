# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        i = list1
        j = list2
        sentinel = curr = ListNode()

        while i and j:
            if i.val < j.val:
                curr.next = i
                curr = curr.next
                i = i.next
            else:
                curr.next = j
                curr = curr.next
                j = j.next
        
        if i:
            curr.next = i
        elif j:
            curr.next = j
        
        return sentinel.next
            