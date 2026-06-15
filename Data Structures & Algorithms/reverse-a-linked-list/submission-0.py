# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        front, back = head, None
        nn = ListNode()
        while front:
            nn = front.next
            front.next = back
            back = front
            front = nn
        return back