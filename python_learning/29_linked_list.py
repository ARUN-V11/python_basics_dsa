# Linked list: A Linked List is a linear data structure made up of nodes, where each node contains data and a reference (next) to the next node.

# Note : Just created node. which is separate now.

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

first = Node(10)
print(first.data)                   # output : 10 
print(first.next)                   # output : None
second = Node(20)
print(second.data)                  # output : 20
print(second.next)                  # output : None   

# Note : now we are going to link the nodes

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

first = Node(10)
second = Node(20)
first.next = second
second.next = Node(30)

print(first.next)                   # output : <__main__.Node object at 0x103984910> . It display the next node address
print(first.next.data)              # output : 20. It displays the actual data value
print(second.next.data)
print(first.next.next.data)         # output : 30. 


# Linked List Traversal: Traversal is the process of visiting each node in a linked list, starting from the head and moving through the next references until None is reached.

class Node:
    def __init__(self,data):
        self.data = data 
        self.next = None

first = Node(10)
second = Node(20)
third = Node(30)

first.next = second
second.next = third

current = first
while current is not None:
    print(current.data)
    current = current.next


# now going to create two class one is for Node creation another one is for LinkedList.

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def display(self):
        current = self.head
        while current is not None:
            print(current.data)
            current = current.next

myList = LinkedList()
myList.head = Node(10)
myList.head.next = Node(20)
myList.head.next.next = Node(30)
myList.display()


# we don't need to link the value one by one manually. we write an append method in 

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self,data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return 
        current = self.head

        while current.next  is not None:
            current = current.next
        current.next = new_node



    def display(self):
        current = self.head
        while current is not None:
            print(current.data)
            current = current.next

myList = LinkedList()
myList.append(10)
myList.append(20)
myList.append(30)
myList.display()


# now we have to insert the new node in beginning

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class linkedlist:
    def __init__(self):
        self.head = None

    def append(self,data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next
        current.next = new_node

    def display(self):
        current = self.head
        while current is not None:
            print(current.data)
            current = current.next

    def insert_begining(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_position(self,data,position):
        if position < 1:
            print("invalid")
            return

        new_node = Node(data)

        if position == 1:
            new_node.next = self.head
            self.head = new_node
            return

        current = self.head

        for i in range(position-2):
            if current is None:
                print("invalid")
                return
            current = current.next

        if current is None:
            print("invalid")
            return 

        new_node.next = current.next
        current.next = new_node            

    def deletebeginning(self):
        if self.head is None:
            print("list is empty")
            return
        self.head = self.head.next
        

    def delete_value(self,value):
        if self.head is None:
            print("list is empty")
            return

        if self.head.data == value:
            self.head = self.head.next
            return

        current = self.head

        while current.next is not None:
            if current.next.data == value:
                current.next = current.next.next 
                return
            current = current.next

        print("value is not found")

    def delete_last(self):
        if self.head is None:
            print("list empty")
            return
        
        if self.head.next is None:
            self.head = None
            return

        current = self.head

        while current.next.next is not None:
           current = current.next

        current.next = None

    def search(self,value):
        current = self.head

        while current is not None:
            if current.data == value:
                print("value found")
                return
            current = current.next

        print("value not found")

    def count_nodes(self):

        count = 0
        current = self.head

        if current is None:
            print("linkedlist is empty")
            return

        while current is not None:
            count += 1
            current = current.next
        print(count)
        
    

mylist = linkedlist()
mylist.append(10)
mylist.append(20)
mylist.append(30)
mylist.insert_begining(5)

mylist.delete_value(20)
mylist.insert_at_position(15,2)
mylist.display()
mylist.delete_last()
mylist.display()
mylist.search(15)
mylist.count_nodes()