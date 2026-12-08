'''
Challenge: Design Double-Ended Queue (Deque)
    Implement a double-ended queue (deque) using a doubly linked list
    Your Deque class should support the following operations:
        - insertFront(value: int) -> bool: Adds an item at the infront of the deque. Returns True if the operation is successful.
        - insertLast(value: int) -> bool: Adds an item at the back of the deque. Returns True if the operation is successful.
        - deleteFront() -> bool: Deletes an item from the front of the deque. Returns True if the operation is successful.
        - deleteLast() -> bool: Deletes an item from the back of the deque. Returns True if the operation is successful.
        - getFront() -> int: Returns the front item from the deque. If the deque is empty, return -1.
        - getRear() -> int: Returns the last item from the deque. If the deque is empty, return -1.
        - isEmpty() -> bool: Returns True if the deque is empty, otherwise False.
    
    Constraints:
        - All operations should run in O(1) time.
        - The deque may contain duplicate values.
        - The deque is initially empty.
    
Example:
    deque = MyCircularDeque(3)

    deque.insertLast(1)   # True
    deque.insertLast(2)   # True
    deque.insertFront(3)  # True
    deque.insertFront(4)  # False (deque is full)

    deque.getRear()       # 2
    deque.isEmpty()       # False
    deque.deleteLast()    # True
    deque.insertFront(4)  # True
    deque.getFront()      # 4

Your task: Implement the class without using Python's built-in collections.deque.

'''

class Node:
    def __init__(self, value=0):
        self.value = value
        self.prev = None
        self.next = None


class MyCircularDeque:

    def __init__(self, k: int):
        self.capacity = k
        self.size = 0
        self.head = None
        self.tail = None

    def insertFront(self, value: int) -> bool:
        if self.capacity == self.size:
            return False
        
        if self.head is None:
            self.head = Node(value)
            self.tail = self.head
        else:
            new_node = Node(value)
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

        self.size += 1

        return True

    def insertLast(self, value: int) -> bool:
        if self.capacity == self.size:
            return False

        if self.tail is None:
            self.head = Node(value)
            self.tail = self.head
        else:
            new_node = Node(value)
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

        return True

    def deleteFront(self) -> bool:
        if self.size == 0:
            return False

        if self.size == 1:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None

        self.size -= 1

        return True

    def deleteLast(self) -> bool:
        if self.size == 0:
            return False

        if self.size == 1:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None

        self.size -= 1

        return True

    def getFront(self) -> int:
        return self.head.value if self.head else -1

    def getRear(self) -> int:
        return self.tail.value if self.tail else -1

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.capacity


if __name__ == '__main__':
    deque = MyCircularDeque(3)
    
    assert deque.insertLast(1) == True
    assert deque.insertLast(2) == True
    assert deque.insertFront(3) == True
    assert deque.insertFront(4) == False, "deque is full"

    assert deque.getRear() == 2
    assert deque.isEmpty() == False
    assert deque.deleteLast() == True
    assert deque.insertFront(4) == True
    assert deque.getFront() == 4

    deque = MyCircularDeque(4)

    deque.insertLast(10)
    deque.insertLast(20)
    deque.insertFront(5)
    deque.insertFront(1)

    deque.deleteFront()
    deque.deleteLast()

    print(deque.getFront())  # 5
    print(deque.getRear())   # 10
