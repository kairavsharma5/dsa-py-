class Solution(object):

    def find_nth_node(self, temp, n):
        count = 1
        while temp is not None:
            if count == n:
                return temp
            count += 1
            temp = temp.next
        return temp

    def rotateRight(self, head, k):
        if head is None or head.next is None or k == 0:
            return head

        length = 1
        tail = head
        while tail.next is not None:
            length += 1
            tail = tail.next

        k = k % length
        if k == 0:
            return head

        tail.next = head                 # make the list a circle

        new_last_node = self.find_nth_node(head, length - k)

        head = new_last_node.next        # the node after it is the new head
        new_last_node.next = None        # break the circle

        return head