Prev=None
temp=self.head
while(temp is not None):
    Next=temp.next
    temp.prev=temp.next
    temp.next=Prev
    Prev=temp
    temp=Next
self.head=Prev