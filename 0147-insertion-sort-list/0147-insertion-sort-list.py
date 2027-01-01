# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: ListNode | None) -> ListNode | None:
        # 1. Traverse the original linked list.
        dummy=ListNode()
        cur=head
        # 2. Pick the current node.
        while cur:
            nxt=cur.next
            prev=dummy
            while prev.next and prev.next.val<cur.val:
                prev=prev.next
            cur.next=prev.next
            prev.next=cur
            cur=nxt

        # 3. Find its correct position in the sorted portion.

        # 4. Insert the node.

        return dummy.next