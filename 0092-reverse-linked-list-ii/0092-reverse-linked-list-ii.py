# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        if head==None or head.next==None:
            return head
        cnt=0
        temp=head
        prev=None
        while cnt<left-1:
            prev=temp
            temp=temp.next
            cnt+=1
        st=temp
        cnt=left
        while cnt<right:
            temp=temp.next
            cnt+=1
        reversehead=temp.next
        temp.next=None
        curr=st
        prev1=None 
        while curr:
            nxt=curr.next
            curr.next=prev1
            prev1=curr
            curr=nxt
        if prev:
            prev.next=prev1
        else:
            head=prev1
        st.next=reversehead
        return head