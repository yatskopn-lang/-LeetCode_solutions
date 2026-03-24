# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        head = ListNode()
        curr = head
        left = 0
        while l1 or l2:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0
            if val1 + val2 + left > 9:
                val = (val1 + val2 + left) % 10
                left = (val1 + val2 + left) // 10
            else:
                val = val1 + val2 + left
                left = 0
            if l1:
                l1 = l1.next
            else:
                l1 = None
            if l2:
                l2 = l2.next
            else:
                l2 = None

            # curr.next = ListNode()
            # curr = curr.next
            curr.next = ListNode(val)
            curr = curr.next
        if left != 0:
            curr.next = ListNode(left)
            curr = curr.next
        return head.next
