# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        prob = head
        priv = ListNode(0)
        priv.next = head
        new_head = priv
        while prob:
            if prob.next and prob.val == prob.next.val:
                while prob.next and prob.val == prob.next.val:
                    prob = prob.next
                priv.next = prob.next
            else:
                priv = priv.next
            prob = prob.next
        return new_head.next
