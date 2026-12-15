# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if head==None or head.next==None:
            return head
        fast=head
        slow=head.next
        evenhead=slow
        while slow and slow.next:
            fast.next=fast.next.next
            fast=fast.next
            slow.next=slow.next.next
            slow=slow.next
        fast.next=evenhead
        return head