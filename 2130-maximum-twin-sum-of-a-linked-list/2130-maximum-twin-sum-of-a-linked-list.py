# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:

        arr = []

        temp = head

        while temp:
            arr.append(temp.val)
            temp = temp.next

        ans = 0
        l = 0
        r = len(arr) - 1

        while l < r:
            ans = max(ans, arr[l] + arr[r])
            l += 1
            r -= 1

        return ans