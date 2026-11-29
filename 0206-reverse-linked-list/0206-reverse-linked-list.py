# # Definition for singly-linked list.
# # class ListNode:
# #     def __init__(self, val=0, next=None):
# #         self.val = val
# #         self.next = next
# class Solution:
#     def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
#         stack = []
#         temp = head
#         if not head :
#             return None
#         while temp :
#             stack.append(temp)
#             temp = temp.next
#         new_head = stack.pop()
#         curr = new_head
#         while stack :
#             node = stack.pop()
#             curr.next = node
#             curr = curr.next
#         curr.next = None
#         return new_head

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head

        while curr:
            nxt = curr.next  # Save next node before overwriting curr.next
            curr.next = prev # Flip pointer backward
            prev = curr      # Advance prev
            curr = nxt       # Advance curr

        return prev