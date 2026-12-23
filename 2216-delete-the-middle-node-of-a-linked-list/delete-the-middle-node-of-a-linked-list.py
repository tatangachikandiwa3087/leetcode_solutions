# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        temp=head
        if head.next==None:
            return None
        slow=fast=head
        prex=None
        while fast!=None and fast.next!=None:
            prex=slow
            slow=slow.next
            fast=fast.next.next
        prex.next=slow.next
        return head