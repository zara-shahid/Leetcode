
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:

        less_h = ListNode(0)
        greater_h = ListNode(0)

        less = less_h
        greater = greater_h

        curr = head

        while curr:
            next_node = curr.next

            if curr.val < x:
                less.next = curr
                less = less.next
            else:
                greater.next = curr
                greater = greater.next

            curr = next_node

        # Connect the two lists
        greater.next = None
        less.next = greater_h.next

        return less_h.next
