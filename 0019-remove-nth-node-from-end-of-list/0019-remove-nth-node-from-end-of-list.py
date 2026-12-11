
class Solution(object):
    def removeNthFromEnd(self, head, n):

        length = 0
        curr = head

        # Count nodes
        while curr:
            length += 1
            curr = curr.next

        # Handle deletion of head
        if length == n:
            return head.next

        # Find node before the target
        curr = head

        for i in range(length - n - 1):
            curr = curr.next

        # Delete target node
        curr.next = curr.next.next

        return head

        