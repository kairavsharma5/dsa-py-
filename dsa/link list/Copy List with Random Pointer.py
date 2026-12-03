class Solution:
    def copyRandomList(self, head):
        if head is None:
            return None

        # Step 1: put a copy of every node right after the original node
        temp = head
        while temp:
            copy_node = Node(temp.val)
            copy_node.next = temp.next
            temp.next = copy_node
            temp = copy_node.next

        # Step 2: connect the random pointers of the copies
        temp = head
        while temp:
            copy_node = temp.next
            if temp.random:
                copy_node.random = temp.random.next
            else:
                copy_node.random = None
            temp = copy_node.next

        # Step 3: separate the copy list from the original list
        temp = head
        dummy = Node(-1)
        res = dummy
        while temp:
            res.next = temp.next
            res = res.next
            temp.next = temp.next.next
            temp = temp.next

        return dummy.next