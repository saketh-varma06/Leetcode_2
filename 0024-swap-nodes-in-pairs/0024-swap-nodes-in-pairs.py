# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapPairs(self, head):
        dummy = ListNode(None)
        dummy.next=head
        prev=dummy

        while prev.next and prev.next.next:
            first = prev.next
            second = prev.next.next
            nextnode=second.next

            second.next=first
            first.next=nextnode
            prev.next=second
            prev=first
        return dummy.next