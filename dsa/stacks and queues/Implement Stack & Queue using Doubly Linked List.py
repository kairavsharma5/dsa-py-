class Node:
    # Constructor to initialize a new node
    def __init__(self, data):
        self.data = data
        self.next = None    # next is the link to the next node

class MyStack:
    def __init__(self):
        # Stack top pointer (None means stack is empty)
        self.top = None

    # Push operation: insert data at the top of the stack
    def push(self, data):
        new_node = Node(data)      # create a new node
        new_node.next = self.top   # next of new node points to old top
        self.top = new_node        # move top to new node

    # Pop operation: remove and return data from top of stack
    def pop(self):
        if self.top is None:
            return -1              # stack is empty
        popped = self.top.data     # get top data
        self.top = self.top.next   # move top to next node
        return popped

    












#queue

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class MyQueue:
    def __init__(self):
        self.front = None  # Points to front node
        self.rear = None   # Points to rear node

    # Push operation: add at rear
    def push(self, item):
        new_node = Node(item)
        # Empty queue: front and rear both point to new node
        if self.rear is None:
            self.front = self.rear = new_node
            return
        # Attach new node to rear and update rear pointer
        self.rear.next = new_node
        self.rear = new_node

    # Pop operation: remove from front
    def pop(self):
        if self.front is None:
            return -1  # Queue empty
        popped = self.front.data
        self.front = self.front.next
        # If queue becomes empty, rear also must be None
        if self.front is None:
            self.rear = None
        return popped