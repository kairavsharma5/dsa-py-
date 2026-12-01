class Solution(object):

    def find_kth_node(self, temp, k):
        k -= 1
        while temp is not None and k > 0:
            k -= 1
            temp = temp.next
        return temp

    def reverse(self, head):
        prev = None
        curr = head
        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev

    def reverseKGroup(self, head, k):
        temp = head
        prev_node = None

        while temp is not None:
            k_th_node = self.find_kth_node(temp, k)

            if k_th_node is None:
                if prev_node is not None:
                    prev_node.next = temp
                break

            next_node = k_th_node.next
            k_th_node.next = None
            self.reverse(temp)

            if temp == head:
                head = k_th_node
            else:
                prev_node.next = k_th_node

            prev_node = temp
            temp = next_node

        return head