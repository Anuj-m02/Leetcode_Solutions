# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#TIME COMPLEXITY O(LOGN**2)
from collections import deque
class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        if root == None :
            return 0
        lh = self.findleft(root)
        rh = self.findright(root)
        if lh == rh :
            return 2**lh - 1
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)
        
    def findleft(self,root):
        count = 0
        while root :
            count += 1
            root = root.left
        return count

    def findright(self,root):
        count = 0
        while root :
            count += 1
            root = root.right
        return count

