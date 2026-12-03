# Tree basic concept code:

class Node:
    def __init__(self,data):
        self.data = data
        self.children = []


root = Node("a")
b = Node("b")
c = Node("c")
d = Node("d")

root.children = [b,c,d]

def print_tree(node,level = 0):
    print(" " * level + node.data)

    for child in node.children:
        print(child,level + 1)

print_tree(root)                    # complexity : O(n), space complexity : O(h)



# child for c

class Node:
    def __init__(self,data):
        self.data = data
        self.children = []
        
root = Node("a")
b = Node("b")
c = Node("c")
d = Node("d")

e = Node("e")
f = Node("f")
g = Node("g")

root.children = [b,c,d]

c.children = [e,f,g]

def print_node(node,level = 0):
    print(" "*level+node.data)
    
    for child in node.children:
        print_node(child , level + 1)

print_node(root)                     # complexity : O(n), space complexity : O(h)

# binary tree representation:

class Node:
    def __init__ (self,data):
        self.data = data
        self.left = None
        self.right = None


root = Node("a")
root.left = Node("b")
root.right = Node("c")

print(root.left.data)
print(root.right.data)              # complexity : O(1), space complexity : O(1)


# inorder traversal:

class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None


def inorder(root):

    if root is None:
        return 

    inorder(root.left)
    print(root.data, end = " ")
    inorder(root.right)


root = Node("A")
root.left = Node("B")
root.right = Node("C")

root.left.left = Node("D")
root.left.right = Node("E")

inorder(root)                       # complexity : O(n), space complexity : O(h)

# preorder traversal:

class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

def preorder(root):
    
    if root is None:
        return 
    
    print(root.data, end = " ")
    preorder(root.left)
    preorder(root.right)

root = Node("A")
root.left = Node("B")
root.right = Node("C")

root.left.left = Node("D")
root.left.right = Node("E")

preorder(root)                     # complexity : O(n), space complexity : O(h)


# postorder traversal:

class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

def postorder(root):
    if root is None:
        return 
    
    postorder(root.left)
    postorder(root.right)
    print(root.data, end = " ")

root = Node("A")
root.left = Node("B")
root.right = Node("C")

root.left.left = Node("D")
root.left.right = Node("E")

postorder(root)                     # complexity : O(n), space complexity : O(h)


