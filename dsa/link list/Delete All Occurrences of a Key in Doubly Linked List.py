def delete_all_occurrences(head, key):
    temp = head
    while temp is not None:
        nxt = temp.next
        if temp.val == key:
            if temp.prev is not None:
                temp.prev.next = nxt
            else:
                head = nxt
            if nxt is not None:
                nxt.prev = temp.prev
        temp = nxt
    return head