# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        head1, head2 = list1, list2
        if not head1 and not head2:
            return None
        if head1 and not head2:
            return head1
        if not head1 and head2:
            return head2
        if head1.val <= head2.val:
            head = ListNode(val = head1.val)
            head1 = head1.next
        else:
            head = ListNode(val = head2.val)
            head2 = head2.next
        tmp = head
        while head1 and head2:
            val1 = head1.val
            val2 = head2.val
            if val1 <= val2:
                head.next = ListNode(val = val1)
                head1 = head1.next
            else:
                head.next = ListNode(val = val2)
                head2 = head2.next
            head = head.next
        if not head1:
            head.next = head2
        else:
            head.next = head1 
        return tmp