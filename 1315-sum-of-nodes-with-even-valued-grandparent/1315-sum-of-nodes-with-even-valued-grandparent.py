# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumEvenGrandparent(self, root: TreeNode | None) -> int:
        ans=0
        def solve(root,parent,grand):
            nonlocal ans
            if not root:
                return
            if grand!=None and grand%2==0:
                ans+=root.val
            solve(root.right,root.val,parent)
            solve(root.left,root.val,parent)
        solve(root,None,None)
        return ans