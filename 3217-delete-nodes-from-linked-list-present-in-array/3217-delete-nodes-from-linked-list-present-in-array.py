# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
        numSet=set(nums)
        dummy=ListNode()
        dummy.next=head
        cur=head
        prev=dummy
        while cur:
            if cur.val in numSet:
                prev.next=cur.next
                cur=cur.next
            else:
                prev=cur
                cur=cur.next
        return dummy.next