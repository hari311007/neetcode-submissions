# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count=0
        tail=head
        while tail is not None:
            count+=1
            tail=tail.next
        temp=head
        req_val=count-n
        
        if req_val==0:
            return head.next
        
        for i in range(req_val-1):
             temp=temp.next
        temp.next=temp.next.next
        return head

        