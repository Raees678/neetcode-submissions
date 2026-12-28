# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        def merge(i, j):
            if i == j:
                return lists[i]

            l1 = lists[i]
            l2 = lists[j]
            curr = merged = ListNode(-1)
            while l1 and l2:
                if l1.val < l2.val:
                    curr.next = l1
                    l1 = l1.next
                    curr = curr.next
                    curr.next = None
                else:
                    curr.next = l2
                    l2 = l2.next
                    curr = curr.next
                    curr.next = None
            
            if l1:
                curr.next = l1
            if l2:
                curr.next = l2
            
            return merged.next

        n = len(lists)
        while n > 1:
            l = 0
            r = n - 1

            while l < r:
                lists[l] = merge(l, r)
                l += 1
                r -= 1
            
            n = math.ceil(n / 2)

        return lists[0] if lists else None
                    


