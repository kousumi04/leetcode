# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        arr=[]
        cur=head
        while cur:
            arr.append(cur.val)
            cur=cur.next
        l=len(arr)
        arr[k-1],arr[l-k]=arr[l-k], arr[k-1]
        i=0
        cur=head
        while cur:
            cur.val=arr[i]
            i+=1
            cur=cur.next
        return head
