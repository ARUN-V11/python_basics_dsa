# 1.Reverse the linkedlist 
# Given linked list : 1 -> 2 -> 3 -> None
# Output : 3 -> 2 -> 1 -> None

# Reverse the linkedlist

class Node: 
    def __init__ (self,data):
        self.data = data
        self.next = None
        
def reverse_linked_list(head):
    prev = None
    current = head
    
    while current is not None:
        next_new = current.next
        current.next = prev
        
        prev = current
        current = next_new
    return prev
        
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)

print("original linked list")

temp = head
while temp is not None:
    print(temp.data ,end = " -> ")
    temp = temp.next
print("None")

rev =  reverse_linked_list(head)

print("reverse linked list")

temp_rev = rev

while temp_rev is not None:
    print(temp_rev.data , end = " -> ")
    temp_rev = temp_rev.next
print("None")                                       # complexity : O(n), space complexity : O(1)


'''

Linked List – Interview Questions

2. Find Middle Node of a Linked List

Common interview questions:

1. Given the head of a singly linked list, find and return the middle node.
2. Find the middle element of a linked list in one traversal.
3. Find the middle node without knowing the length of the linked list beforehand.
4. Solve the problem using O(1) extra space.

Example 1:
Input:  1 → 2 → 3 → 4 → 5 → None
Output: 3

Example 2:
Input:  1 → 2 → 3 → 4 → 5 → 6 → None
Output: 4

Important: If the list contains an even number of nodes, return the second middle node.

Expected approach: Slow and Fast Pointers
Time Complexity: O(n)
Space Complexity: O(1)


'''

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        
def middle_of_linkedlist(head):
    
    slow = head
    fast = head
    
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        
    return slow
        

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)

middle = middle_of_linkedlist(head)

print(middle.data)      # complexity : O(n) , space complexity : O(1)

"""

3. Linked List Cycle Detection

Common interview questions:

1. Given the head of a linked list, determine whether the list contains a cycle.
2. Check whether a linked list contains a loop.
3. Determine whether any node in the linked list points back to a previously visited node.
4. Detect a cycle without using extra space.
5. Solve the problem using O(1) extra space.

Example 1 — Cycle exists:
1 → 2 → 3 → 4 → 5
        ↑       ↓
        ← ← ← ←

Output: True

Example 2 — No cycle:
1 → 2 → 3 → 4 → 5 → None

Output: False

"""

class Node:
    def __init__ (self,data):
        self.data = data
        self.next = None
        
def cycle_linked_list(head):
    
    slow = head
    fast = head
    
    while fast is not None and fast.next is not None:
        slow = slow.next 
        fast = fast.next.next 
        
        if slow == fast:
            return True
    
    return False
        
head = Node(1)
head.next = Node(2)
head.next.next = Node(3)  
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)
head.next.next.next.next.next = head.next.next

cycle = cycle_linked_list(head)

print(cycle)                # complexity : O(n), space complexity : O(1)

"""
4. Merge Two Sorted Linked Lists

Interview-la epdi kepanga?

* “Given the heads of two sorted linked lists, merge them into one sorted linked list.”
* “Merge two sorted linked lists without changing the sorted order.”
* “Can you solve it in O(n + m) time?”

List 1: 1 → 3 → 5 → None
List 2: 2 → 4 → 6 → None

Output: 1 → 2 → 3 → 4 → 5 → 6 → None

"""

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        
def mergetwosortedlinkedlist(list1,list2):
    
    dummy = Node(0)
    
    current = dummy
    
    while list1 and list2:
        if list1.data < list2.data:
            current.next = list1
            list1 = list1.next
            current = current.next
        else:
            current.next = list2
            list2 = list2.next
            current = current.next
            
    if list1:
        current.next = list1
    else:
        current.next = list2
    
    return dummy.next
        
head = Node(1)
head.next = Node(3)
head.next.next = Node(5)

head2 = Node(2)
head2.next = Node(4)
head2.next.next = Node(6)

merge = mergetwosortedlinkedlist(head,head2)

while merge is not None:
    print(merge.data , end =" -> ")
    merge = merge.next
print("None")                       # complexity : O(n+m), space complexity : O(1)

"""
5. Remove Duplicates from Sorted Linked List

Interview-la epdi kepanga?

* “Given a sorted linked list, remove duplicate elements.”
* “Modify the linked list so that each value appears only once.”
* “Solve it in O(n) time.”

Input:  1 → 1 → 2 → 3 → 3 → 4 → None

Output: 1 → 2 → 3 → 4 → None

"""


class Node: 
    def __init__(self,data):
        self.data = data
        self.next = None

def removeduplicatesortedlinkedlist(head):

    current = head

    while current and current.next:
        if current.data == current.next.data:
            current.next = current.next.next
        else:
            current = current.next

    return head


head = Node(1)
head.next = Node(1)
head.next.next = Node(2)
head.next.next.next = Node(3)
head.next.next.next.next = Node(3)
head.next.next.next.next.next = Node(4)

remove = removeduplicatesortedlinkedlist(head)

while remove is not None:
    print(remove.data,end=" -> ")
    remove = remove.next
print("None")                       # complexity : O(n) , space complexity : O(1)


"""
6: Remove Nth Node From End

Problem:

Given the head of a singly linked list and an integer n, remove the nth node from the end of the list and return the updated head.

Example:

Input:
Linked List = 1 → 2 → 3 → 4 → 5 → 6
n = 3

Output:
1 → 2 → 3 → 5 → 6 → None

"""

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

def remove_nth_node(data,n):

    dummy = Node(0)
    dummy.next = data

    slow = dummy
    fast = dummy

    for _ in range(n+1):
        fast = fast.next

    while fast is not None:
        slow = slow.next
        fast = fast.next

    slow.next = slow.next.next

    return dummy.next

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)

remove = remove_nth_node(head,2)

while remove is not None:
    print(remove.data, end =" -> ")
    remove = remove.next
print("None")                           # complexity : O(n), space complexity : O(1)




"""

7: Linked List Cycle II – Find the Starting Node

Problem Statement:

Given the head of a singly linked list, determine whether the linked list contains a cycle.

A cycle exists if a node in the linked list can be visited again by continuously following the next pointer.

If a cycle exists, return the node where the cycle begins. If there is no cycle, return None.

Example 1:

1 → 2 → 3 → 4 → 5 → 6
        ↑           ↓
        └───────────┘

Output: Node with value 3

Example 2:

1 → 2 → 3 → 4 → None

Output: None

"""

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

def first_nodeof_cycle(head):
    slow = head
    fast = head


    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            slow = head

            while slow != fast:
                slow = slow.next
                fast = fast.next

            return slow
    return None
    


head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)
head.next.next.next.next.next = Node(6)
head.next.next.next.next.next.next = head.next.next

cycle = first_nodeof_cycle(head)
print(cycle.data)                           # complexity : O(n) , space complexity : O(1)


"""
8. Problem Statement:

Given the head of a singly linked list, determine whether the linked list is a palindrome.

A linked list is called a palindrome if its elements read the same forward and backward.

Return True if the linked list is a palindrome; otherwise, return False.

Example 1:

Input:
1 → 2 → 3 → 2 → 1

Output:
True

Example 2:

Input:
1 → 2 → 2 → 1

Output:
True

Example 3:

Input:
1 → 2 → 3

Output:
False

Expected Complexity:

* Time Complexity: O(n)
* Space Complexity: O(1)

Topic: Linked List – Slow & Fast Pointers, Reversing Linked List, Two Pointers

"""

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

def is_pallindrome(head):
    slow = head
    fast = head
    
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    
    prev = None
    current = slow.next
    
    while current is not None:
        next_node = current.next
        current.next = prev
        
        prev = current
        current = next_node
        
    slow = head
    
    while prev is not None:
        if slow.data != prev.data:
            return False
        
        slow = slow.next
        prev = prev.next
    
    return True
    
head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(2)
head.next.next.next.next = Node(1)

pallindrome = is_pallindrome(head)

print(pallindrome)              # complexity : O(n), space complexity : O(1)


"""

Problem 9: Intersection of Two Linked Lists

Problem Statement:

Given the heads of two singly linked lists, headA and headB, return the node at which the two linked lists intersect.

If the two linked lists do not intersect, return None.

Important:

* The intersection must be based on the same node reference (memory address), not the node’s data value.
* Two nodes having the same value do not mean that they are intersecting.
* After the intersection point, both linked lists share the same remaining nodes.

Example:

List A: 1 → 2 → 3 ─┐
                   ├→ 4 → 5 → None
List B: 6 → 7 ─────┘

Output:

Node with value 4

Expected Complexity:

* Time Complexity: O(m + n)
* Space Complexity: O(1)

Where m and n are the lengths of the two linked lists.

"""

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        
def intersection_node(headA,headB):
    
    p1 = headA
    p2 = headB
    
    while p1 is not p2:
        p1 = p1.next
        if p1 is None:
            p1 = headB
        p2 = p2.next
        if p2 is None:
            p2 = headA
    return p1
        

        
headC = Node(4)

headA = Node(1)
headA.next = Node(2)
headA.next.next = Node(3)
headA.next.next.next= headC

headB = Node(1)
headB.next = Node(2)
headB.next.next = Node(3)
headB.next.next.next= headC

intersection = intersection_node(headA,headB)
print(intersection.data)            # complexity : O(n+m), space complexity : O(1)



"""
10. Linked List – Add Two Numbers (Interview Questions)

You are given two non-empty linked lists representing two non-negative integers. The digits are stored in reverse order, and each node contains a single digit.

Add the two numbers and return the sum as a linked list.

Example:

Input:

List 1: 2 → 4 → 3

List 2: 5 → 6 → 4

Output:

7 → 0 → 8

Explanation: 342 + 465 = 807.

"""

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

def addtwonumber(list1,list2):

    dummy = Node(0)

    current = dummy

    p1 = list1
    p2 = list2
    carry = 0

    while p1 or p2 or carry:
        if p1:
            val1 = p1.data
        else:
            val1 = 0

        if p2:
            val2 = p2.data
        else:
            val2 = 0

        total = val1 + val2 + carry

        digit = total % 10
        carry = total // 10

        current.next = Node(digit)
        current = current.next

        if p1:
            p1 = p1.next
        if p2:
            p2 = p2.next

    return dummy.next


heada = Node(3)
heada.next = Node(4)
heada.next.next = Node(2)

headb = Node(4)
headb.next = Node(6)
headb.next.next = Node(5)

addtwo = addtwonumber(heada,headb)

while addtwo is not None:
    print(addtwo.data, end = "->")
    addtwo = addtwo.next            # complexity : O(max(m,n)), space complexity : O(max(m,n))



