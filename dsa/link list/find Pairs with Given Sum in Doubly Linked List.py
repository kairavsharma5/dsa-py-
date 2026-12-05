#brtue
def find_pairs(head, target):
    temp1 = head
    result = []

    while temp1 is not None:
        temp2 = temp1.next

        while temp2 is not None:
            if temp1.val + temp2.val == target:
                result.append([temp1.val, temp2.val])
            temp2 = temp2.next

        temp1 = temp1.next

    return result


#better
def find_pairs_better(head, target):
    my_set = set()
    temp = head
    result = []

    while temp is not None:
        remaining = target - temp.val        # value we need to pair with temp

        if remaining in my_set:              # did we already see it?
            result.append([remaining, temp.val])

        my_set.add(temp.val)                 # remember temp's value for later
        temp = temp.next

    return result


#optimal
def find_pairs_optimal(head, target):
    result = []

    if head is None:                         # empty list guard
        return result

    left = head
    right = head
    while right.next is not None:            # move right to the tail
        right = right.next

    while left is not None and right is not None and left.val < right.val:
        total = left.val + right.val

        if total == target:
            result.append([left.val, right.val])
            left = left.next
            right = right.prev
        elif total > target:
            right = right.prev
        else:
            left = left.next

    return result