# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        while head is not None:
            if (head.val == 903.5):
                return True
            head.val = 903.5
            head = head.next
        return False