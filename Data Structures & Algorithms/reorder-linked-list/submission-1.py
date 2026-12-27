# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        dummy=ListNode()
        curr=dummy
        fast=head
        slow=head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        slow.next#is where the second half starts
        #reverse the second half
        second=slow.next
        prev=None
        slow.next=None
        while second:
            upcom=second.next
            second.next=prev
            prev=second
            second=upcom
        prev#new head of the second half
        first=head
        second=prev
        while second:
            temp1,temp2=first.next,second.next
            first.next=second
            second.next=temp1
            first,second=temp1,temp2
        return dummy.next

        