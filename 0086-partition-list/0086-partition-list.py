# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        left=ListNode()
        right=ListNode()
        t1=left
        t2=right
        while head:
            if head.val<x:
                t1.next=head
                t1=t1.next
            else:
                t2.next=head
                t2=t2.next
            head=head.next    
        t1.next=right.next
        t2.next=None
        return left.next