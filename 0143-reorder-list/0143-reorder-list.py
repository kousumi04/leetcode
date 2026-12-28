# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow=fast=head
        while fast!=None and fast.next!=None:
            slow=slow.next
            fast=fast.next.next
        mid=slow
        curr=slow.next
        prev=None
        while curr!=None and curr.next!=None:
            prev=curr.next
            curr.next=prev.next
            prev.next=mid.next
            mid.next=prev
        slow=head
        fast=mid.next
        while fast!=None:
            mid.next=fast.next
            fast.next=slow.next
            slow.next=fast
            slow=fast.next
            fast=mid.next
        return head
