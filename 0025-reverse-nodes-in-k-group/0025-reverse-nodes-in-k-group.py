# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def reverse(start):
            prev = None
            curr = start
            while curr:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            return prev

        def get_kth(node, k):
            while node and k > 1:
                node = node.next
                k -= 1
            return node

        dummy = ListNode(0)
        dummy.next = head
        group_prev = dummy

        while True:
            kth = get_kth(group_prev.next, k)
            if not kth:
                break
            group_end = kth.next

            # Detach and reverse the group
            start = group_prev.next
            kth.next = None
            reversed_head = reverse(start)

            # Reconnect
            group_prev.next = reversed_head
            start.next = group_end  # start is now the tail of reversed group
            group_prev = start

        return dummy.next
