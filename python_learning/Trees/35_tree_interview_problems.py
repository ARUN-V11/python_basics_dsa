# Maximum depth of binary tree

class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None


def max_depth(root):
    if root is None:
        return 0

    left = max_depth(root.left)
    right = max_depth(root.right)

    total = 1 + max(left,right)

    return total


root = Node(1)
root.left = Node(2)
root.right = Node(3)

root.left.left = Node(4)
root.left.right = Node(5)

print(max_depth(root))                  # complexity : O(n), space complexity : O(h)



# Same tree

# Same Tree

class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None



def same_tree(root,root1):
    if root is None and root1 is None:
        return True
        
    if root is None or root1 is None:
        return False
    
    if root.data!=root1.data:
        return False
        
    left = same_tree(root.left,root1.left)
    right = same_tree(root.right,root1.right)
    
    return left and right
    
root = Node(1)
root.left = Node(2)
root.right = Node(3)

root.left.left = Node(4)
root.left.right = Node(5)

root1 = Node(1)
root1.left = Node(2)
root1.right = Node(3)

root1.left.left = Node(4)
root1.left.right = Node(5)



print(same_tree(root,root1))        # complexity : O(n), space complexity : O(h)


# Invert binary tree

"""

Given the root of a binary tree, invert the tree, and return its root.

Inverting a binary tree means swapping the left and right child nodes of every node in the tree.

Example 1:

Input:
root = [4, 2, 7, 1, 3, 6, 9]

Output:
[4, 7, 2, 9, 6, 3, 1]

"""

class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None
        
def invert_binary_tree(root):
    if root is None:
        return None
        
    root.left,root.right = root.right,root.left
    
    invert_binary_tree(root.left)
    invert_binary_tree(root.right)
    
    return root

def preorder(root):
    if root is None:
        return None
    
    print(root.data, end = " ")
    preorder(root.left)
    preorder(root.right)

root = Node(1)
root.left = Node(2)
root.right = Node(3)

root.left.left = Node(4)
root.left.right = Node(5)

invert_binary_tree(root)
preorder(root)                      # complexity : O(n), space complexity : O(h)


# issymmentry

class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

def mirror(left,right):
    
    if left is None and right is None:
        return True
    
    if  left is None or right is None:
        return False
        
    if left.data != right.data:
        return False
    
    outer = mirror(left.left,right.right)
    inner = mirror(left.right,right.left)
    
    return outer and inner
    
def issymmetric(root):
    if root is None:
        return True
        
    return (mirror(root.left,root.right))

root = Node(1)
root.left = Node(2)
root.right = Node(3)

root.left.left = Node(4)
root.left.right = Node(5)

root.right.left = Node(4)
root.right.right= Node(5)


print(issymmetric(root))                # complexity : O(n), space complexity: O(h)


# isbalanced binary tree

class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None


def Balanced_tree(root):
    
    if root is None:
        return True
        
    left = maxdepth(root.left)
    right = maxdepth(root.right)
    
    if abs(left - right)>1:
        return False
        
    return ((Balanced_tree(root.left) and Balanced_tree(root.right)))

def maxdepth(root):
    if root is None:
        return 0
    
    left = maxdepth(root.left)
    right = maxdepth(root.right)
    height = 1 + max(left,right)
    
    return height 
    

root = Node(1)
root.left = Node(2)
root.right = Node(3)

root.left.left = Node(4)
root.left.right = Node(5)


print(Balanced_tree(root))              # complexity : O(n) , space complexity : O(h)


# level order traversal

class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None


def level_order_traversal(root):
    if root is None:
        return 
    
    queue = []
    
    queue.append(root)
    
    while queue:
        current = queue.pop(0)
        print(current.data)
        
        if current.left:
            queue.append(current.left)
        
        if current.right:
            queue.append(current.right)
            
    

root = Node(1)
root.left = Node(2)
root.right = Node(3)

root.left.left = Node(4)
root.left.right = Node(5)


level_order_traversal(root)             # complexity : O(n), space complexity : O(n)


# Diameter of the tree

class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None


def diameter_max(root):
    
    global diameter
    diameter = 0
    
    if root is None:
        return 0
        
    left = diameter_max(root.left)
    right = diameter_max(root.right)
    
    diameter = max(diameter,left+right)
    
    return 1 + max(left,right)        
    

root = Node(1)
root.left = Node(2)
root.right = Node(3)

root.left.left = Node(4)
root.left.right = Node(5)


diameter_max(root)

print(diameter)                 # complexity : O(n), space complexity : O(h)



# IsValid BST

class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

def BST(root,minimum = float("-inf"), maximum = float("inf")):
    if root is None:
        return True

    if root.data <= minimum or root.data >= maximum:
        return False

    left = BST(root.left,minimum,root.data)
    right = BST(root.right,root.data,maximum)

    return left and right




root = Node(5)
root.left = Node(3)
root.right = Node(8)

root.left.left = Node(1)
root.left.right = Node(4)

root.right.left = Node(7)
root.right.right = Node(9)


result = BST(root)
print(result)                   # complexity : O(n), space complexity : O(h)


# Lowest common ancestor:

"""
           10
         /    \
        5      15
       / \
      3   7
         / \
        6   8


p = 6
q = 8

output : 7

"""

class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

def LCA(root,p,q):
    if root is None:
        return None
        
    if p < root.data and q < root.data:
        return LCA(root.left,p,q)
        
    elif p > root.data and q > root.data:
        return LCA(root.right,p,q)
        
    else:
        return root
        

root = Node(10)
root.left = Node(5)
root.right = Node(15)
root.left.left = Node(3)
root.left.right = Node(7)
root.left.right.left = Node(6)
root.left.right.right = Node(8)

p = 6 
q = 8
print(LCA(root,p,q))        # complexity : O(n) , space complexity : O(h)