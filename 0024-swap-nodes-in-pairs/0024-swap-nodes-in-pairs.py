# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapPairs(self, head):
        dummy_head = ListNode()
        dummy_head.next = head
        curr = dummy_head
        while curr.next and curr.next.next:
            temp1 = curr.next
            temp2 = curr.next.next
            curr.next, temp2.next, temp1.next = temp2, temp1, temp2.next
            curr = temp1
        return dummy_head.next