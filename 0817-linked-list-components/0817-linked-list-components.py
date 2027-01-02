# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def numComponents(self, head: ListNode | None, nums: list[int]) -> int:
        numSet=set(nums)
        cur=head
        count=0
        while cur:
            if cur.val in numSet and (cur.next is None or cur.next.val not in numSet) :
                count+=1
            cur=cur.next
        return count
