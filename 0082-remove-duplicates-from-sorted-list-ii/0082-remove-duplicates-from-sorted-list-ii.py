# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        temp=head
        prev=None
        while temp and temp.next:
            if temp.val==temp.next.val:
                data=temp.val
                while temp and temp.val==data:
                    temp=temp.next
                if prev==None:
                    head=temp
                else:
                    prev.next=temp
            else:
                prev=temp
                temp=temp.next
        return head