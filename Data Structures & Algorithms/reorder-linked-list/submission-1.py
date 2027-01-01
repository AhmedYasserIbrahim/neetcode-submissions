# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse(self, head: Optional[ListNode]):
        p = None
        curr = head
        while curr is not None:
            n = curr.next
            curr.next = p
            p = curr
            curr = n
        return p


    def reorderList(self, head: Optional[ListNode]) -> None:
        if head is None or head.next is None or head.next.next is None:
            return
        l1 = head
        length = 0
        while head is not None:
            length+=1
            head = head.next
        mid = length // 2
        head = l1
        for i in range(mid):
            head = head.next
        second = head.next
        head.next = None
        # Now l1 has the first half of the numbers
        l2 = self.reverse(second)
        out = l1
        head = out
        l1 = l1.next
        while l1 is not None and l2 is not None:
            out.next = l2
            l2 = l2.next
            out = out.next
            out.next = l1
            out = out.next
            l1 = l1.next
        if l2 is not None:
            out.next = l2