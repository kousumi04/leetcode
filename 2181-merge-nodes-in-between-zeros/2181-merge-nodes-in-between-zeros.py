# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeNodes(self, head: ListNode | None) -> ListNode | None:
        dummy=ListNode()
        tail=dummy
        cur=head
        total=0
        if cur.val==0:
            cur=cur.next
        while cur:
            
            if cur.val!=0:
                total+=cur.val
            else:
                newNode=ListNode(total)
                tail.next=newNode
                tail=newNode
                total=0
            cur=cur.next
        return dummy.next

