# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        temp1 = headA
        temp2 = headB
        if not temp1 or not temp2 :
            return None
        s = set()
        while temp1 :
            s.add(temp1)
            temp1 = temp1.next
        while temp2 :
            if temp2 in s :
                return temp2
            temp2 = temp2.next
        return None