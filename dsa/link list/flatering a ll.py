class Solution(object):
    def mergeKLists(self, lists):
        arr = []

        def convert(arr):
            n = len(arr)
            if n == 0:
                return None
            head = ListNode(arr[0])
            temp = head
            for i in range(1, n):
                newnode = ListNode(arr[i])
                temp.next = newnode
                temp = temp.next
            return head

        for head in lists:
            temp = head
            while temp is not None:
                arr.append(temp.val)
                temp = temp.next

        arr.sort()
        headd = convert(arr)
        return headd