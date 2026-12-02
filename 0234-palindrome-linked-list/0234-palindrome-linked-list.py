# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: bool
        """
        slow=head
        fast=head 
        while fast and fast.next:
            slow=slow.next
            fast= fast.next.next
        curr=slow
        prev=None
        while curr:
            next_node=curr.next
            curr.next=prev
            prev=curr
            curr=next_node
        first=head
        second=prev
        while second:
            if first.val != second.val:
                return False 
            else:
                first=first.next
                second =second.next
        return True
