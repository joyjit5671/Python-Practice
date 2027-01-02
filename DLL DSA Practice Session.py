class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None

class DLL:
    def __init__(self, value):
        new_node = Node(value=value)
        self.head = new_node
        self.tail = new_node
        self.prev = new_node
        self.length += 1

    def append(self, value):
        if self.head is None:
            new_node = Node(value = value)
            self.head = new_node
            self.tail = new_node
            self.prev = None
            self.length += 1
        else:
            new_node = Node(value = value)
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node
            self.length += 1

    def __str__(self):
        result = " "
        current_node = self.head
        while current_node is not None:
            result += str(current_node.value)
            if current_node.next is not None:
                print(" <-> ")
            current_node = current_node.next
        return result

    def prepend(self, value):
        if self.head is None:
            new_node = Node(value = value)
            self.head = new_node
            self.tail = new_node
            self.prev = None
            self.length += 1
        else:
            self.head.prev = new_node
            new_node.next = self.head
            self.head = new_node
            self.length += 1

    def reverse_traversal(self):
        if self.head is None:
            return None
        else:
            current_node = self.tail
            while current_node is not None:
                print (current_node.value)
                current_node = current_node.next


    def search(self, value):
        if self.head is None:
            return None
        else:
            current_node = self.head
            while current_node is not None:
                if current_node.value == value:
                    return current_node
                current_node = current_node.next

    def get(self, index):
        if self.head is None:
            return None
        if index < 0 or index >= self.length:
            return None
        if index < self.length // 2:
            current_node = self.head
            for _ in range(index):
                current_node = current_node.next
        else:
            current_node = self.tail
            for _ in range (self.length - 1, index - 1):
                current_node = current_node.prev
            return current_node

    def set(self, index, value):
        if self.head is None:
            return None
        if index < 0 or index >= self.length:
            return None
        else:
            target = self.get(index)
            if target is not None:
                target.value = value
                return True
        return False


    def insert(self, index, value):
        new_node = Node(value = value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.prev = None
        if index <0 or index >= self.length:
            return None
        if index == 0:
            self.prepend(value)
        elif index == self.length - 1:
            self.append(value)
        else:
            current_node = self.head
            for _ in range  (index - 1):
                new_node.next = current_node.next
                current_node.next.prev = new_node
                current_node.next = new_node
                new_node.prev = current_node
            self.length += 1

    def pop_first(self):
        if self.head is None:
            return None
        pop_node = self.head
        pop_node.next = None
        pop_node.next.prev = None
        self.head = pop_node.next
        self.length -= 1
        return pop_node


    def pop(self):
        if self.head is None:
            return False
        pop_node = self.tail
        pop_node.prev = None
        pop_node.prev.next = None
        self.tail = pop_node.prev
        self.length -= 1
        return pop_node


    def remove(self, index):
        if self.head is None:
            return None
        if index < 0 or index >= self.length:
            return None
        if index == 0:
            self.pop_first()
        elif index == self.length - 1:
            self.pop()
        else:
            current_node = self.head
            for _ in range (index - 1):
                current_node.next = current_node.next.next
                current_node.next.next.prev = current_node
                current_node.next = None
                current_node.next.prev = None
            self.length -= 1

            
              
        

    

