"""Create Simple Singly Linked List DS
Write a code in the language of your choice to implement a singly linked list.
 A singly linked list has the following properties:

Each node contains a piece of data. Node class constructor  takes a value as
 an argument and initializes the value attribute of the node.

Each node also holds a reference (or link) to the next node in the list.
 A  next attribute, initialized to None, which will store a reference to the next node in the list.

LinkedList class constructor  takes a value as an argument and creates new node
 object based on Node class with that value.

head and tail attributes of the linked list to point to the new node.

A length attribute, initialized to 1, which represents the current number
 of nodes in the list."""

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1


"""Insertion at the Beginning of a Singly Linked List
Write a function to insert a new element at the beginning of a singly linked list.
 LinkedList and Node class are already provided."""

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def prepend(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.length = 1
        else:
            new_node.next = self.head
            self.head = new_node
            self.length += 1

"""Insertion at the End of a Singly Linked List
Write a method to insert a new element at the end of a singly linked list.
 The logic should cover edge cases such as empty linked list or linked list
   with some elements in it."""

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.length = 1
        else:
            self.tail.next = new_node
            self.tail = new_node
            self.length += 1

"""Deletion from a Singly Linked List
Write a function to delete a node from a singly linked list and return 
deleted_node. The function should take the index(starting from 0) of the node 
to be deleted as a parameter."""

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0
    
    def __str__(self):
        temp_node = self.head
        result = ''
        while temp_node is not None:
            result += str(temp_node.value)
            if temp_node.next is not None:
                result += ' -> '
            temp_node = temp_node.next
        return result
    
    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1

    def get(self, index):
        if index < 0 or index >= self.length:
            return False
        else:
            current = self.head
            for _ in range(index):
                current = current.next
            return current

    def remove(self, index):
        if self.head is None:
            return None
        elif index < 0 or index > self.length:
            return ("Out of Bounds")
        else:
            previous_node = self.get(index = index - 1)
            pop_node = previous_node.next
            previous_node.next = pop_node.next
            pop_node.next = None
            self.length -= 1
            return pop_node


"""Single Linked List Reversal - Write the code to reverse the following linked
list"""
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0
    
    def __str__(self):
        temp_node = self.head
        result = ''
        while temp_node is not None:
            result += str(temp_node.value)
            if temp_node.next is not None:
                result += ' -> '
            temp_node = temp_node.next
        return result
    
    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
        
    def reverse(self):
        prev_node = None
        current_node = self.head
        while current_node is not None:
            next_node = current_node.next
            current_node.next = prev_node
            prev_node = current_node
            current_node = next_node
        self.head, self.tail = self.tail, self.head
        




            



