# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        height = self.f(root)
        if height == -1 :
            return False
        else :
            return True
    def f(self,root):
        if root == None :
            return 0
        lh = self.f(root.left)
        rh = self.f(root.right)
        if lh == -1 or rh == -1 :
            return -1
        if abs(lh-rh) > 1 :
            return -1
        return 1+max(lh,rh)

        