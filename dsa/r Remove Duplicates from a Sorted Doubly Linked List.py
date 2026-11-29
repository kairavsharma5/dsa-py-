def remove_duplicates(head):
    if head is None:
        return head

    curr = head.next                         # start from the second node

    while curr is not None:
        if curr.val == curr.prev.val:        # curr duplicates the node before it

            if curr.prev == head:            # the node to remove is the head
                curr.prev = None
                head = curr
            else:                            # the node to remove is in the middle
                curr.prev.prev.next = curr
                curr.prev = curr.prev.prev

        curr = curr.next

    return head