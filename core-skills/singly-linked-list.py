from typing import List
'''
Source:- https://neetcode.io/problems/singlyLinkedList/question

Challenge: Design Singly Linked List
    Design a Singly Linked List class.

    Your LinkedList class should support the following operations:

        LinkedList() will initialize an empty linked list.
        int get(int i) will return the value of the ith node (0-indexed). If the index is out of bounds, return -1.
        void insertHead(int val) will insert a node with val at the head of the list.
        void insertTail(int val) will insert a node with val at the tail of the list.
        bool remove(int i) will remove the ith node (0-indexed). If the index is out of bounds, return false, otherwise return true.
        int[] getValues() return an array of all the values in the linked list, ordered from head to tail.

Example 1:
    Input: ["insertHead", 1, "insertTail", 2, "insertHead", 0, "remove", 1, "getValues"]
    Output: [null, null, null, true, [0, 2]]

Example 2:
    Input: ["insertHead", 1, "insertHead", 2, "get", 5]
    Output: [null, null, -1]

Note:
    The index int i provided to get(int i) and remove(int i) is guaranteed to be greater than or equal to 0.
'''

class Node:
    def __init__(self, val = 0):
        self.value = val
        self.next = None


class LinkedList:
    
    def __init__(self):
        self.head = Node() # dummy head
        self.tail = self.head
    
    def get(self, index: int) -> int:
        curr = self.head.next

        for _ in range(index):
            if curr is None:
                return -1

            curr = curr.next

        if curr is None:
            return -1

        return curr.value

    def insertHead(self, val: int) -> None:
        new_node = Node(val)
        new_node.next = self.head.next
        self.head.next = new_node

        if self.head == self.tail:
            self.tail = new_node

    def insertTail(self, val: int) -> None:
        new_node = Node(val)
        self.tail.next = new_node
        self.tail = new_node

    def remove(self, index: int) -> bool:
        curr = self.head

        for _ in range(index):
            if curr.next is None:
                return False

            curr = curr.next

        if curr.next == None:
            return False

        if curr.next == self.tail:
            self.tail = curr

        curr.next = curr.next.next

        return True

    def getValues(self) -> List[int]:
        result = []

        curr = self.head.next

        while curr is not None:
            result.append(curr.value)
            curr = curr.next

        return result

if __name__ == '__main__':
    ll = LinkedList()
    ll.insertHead(1)
    ll.insertTail(2)
    ll.insertHead(0)
    ll.remove(1)
    assert ll.getValues() == [0, 2]

    ll2 = LinkedList()
    ll2.insertHead(1)
    ll2.insertHead(2)
    assert ll2.get(5) == -1

    ll3 = LinkedList()
    assert ll3.remove(0) is False

    ll3.insertHead(10)
    assert ll3.remove(0) is True
    assert ll3.getValues() == []

    ll3.insertTail(20)
    assert ll3.getValues() == [20]

    ll3.insertTail(30)
    assert ll3.remove(1) is True
    assert ll3.getValues() == [20]

    ll3.insertTail(40)
    assert ll3.getValues() == [20, 40]

