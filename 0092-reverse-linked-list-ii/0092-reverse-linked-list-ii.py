# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        dummy=ListNode(0, head)
        # reach node at position left
        leftprev=dummy
        cur=head
        for i in range(left-1):
            leftprev=cur
            cur=cur.next 
        # reverse from left to right
        prev=None
        for i in range(right-left+1):
            tempNxt=cur.next
            cur.next=prev
            prev=cur
            cur=tempNxt 
        # update pointers
        leftprev.next.next=cur
        leftprev.next=prev
        return dummy.next