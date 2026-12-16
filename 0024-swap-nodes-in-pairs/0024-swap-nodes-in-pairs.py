# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head
        dummy=ListNode(0)
        dummy.next=head
        temp=head
        prev=dummy
        while temp and temp.next:
            fast=temp.next
            temp.next=fast.next
            fast.next=temp
            prev.next=fast
            prev=temp
            temp=temp.next
        return dummy.next