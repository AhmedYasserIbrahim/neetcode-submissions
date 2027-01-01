# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        pointer = head
        while pointer is not None:
            length += 1
            pointer = pointer.next
        if length <= 1:
            return None
        target = length - n
        pointer = head
        if target == 0:
            return head.next
        for i in range(target-1):
            pointer = pointer.next
        pointer.next = pointer.next.next
        return head