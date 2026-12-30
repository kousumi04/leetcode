# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        arr=[]
        cur=head
        while cur:
            arr.append(cur.val)
            cur=cur.next
        decimal=0
        for dig in arr:
            decimal=decimal*2+dig
        return decimal