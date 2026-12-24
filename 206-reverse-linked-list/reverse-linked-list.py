# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        #get the values into an array
        ls=[]
        temp=head
        while temp!=None:
            ls.append(temp.val)
            temp=temp.next
        #put the values back into the linked list (from backwards)
        temp=head
        for i in range(len(ls)-1, -1, -1):
            temp.val=ls[i]
            temp=temp.next
        return head


        
            