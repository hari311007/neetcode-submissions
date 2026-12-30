# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        tail=head
        count=0
        while tail:
            count+=1
            tail=tail.next
        dummy2=ListNode()
        curr=head
        last=dummy2
        for i in range(count//k):
            hd=curr
            prev=None
            for j in range(k):
                upcom=curr.next
                curr.next=prev
                prev=curr
                curr=upcom
            last.next=prev
            hd.next=curr
            last=hd
        return dummy2.next
        