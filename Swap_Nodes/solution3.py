# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def swapPairs(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        prob = head
        if head and head.next:
            new_head = head.next
        else:
            new_head = head
        priv = None
        while prob and prob.next:
            node1 = prob
            node2 = prob.next
            node1.next= prob.next.next
            node2.next = node1
            if priv:
                priv.next = node2
            priv = node1
            prob = prob.next
        return new_head
