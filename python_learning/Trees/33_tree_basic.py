# Tree

"""

A Tree is a non-linear data structure used to store data in a hierarchical manner.

Unlike Linked Lists, nodes are not connected sequentially. A node can have multiple child nodes.

"""

# Linear vs Non-Linear Data Structure

"""
Linear: Elements are arranged sequentially. Example: Array, Linked List, Stack, Queue.

Non-Linear: Elements are arranged hierarchically or as networks. Example: Tree, Graph.

"""

# Tree terminology

"""
Term:	                Explanation:

Root Node	            Topmost node (A)
Parent Node	            Node that has children
Child Node	            Node connected below a parent
Siblings	            Nodes sharing the same parent (B, C)
Leaf Node	            Node with no children (D, E, F)
Edge	                Connection between two nodes
Subtree	                A node and its descendants

"""

# Binary Tree

"""
A Binary Tree is a type of Tree in which each node can have at most two children.

Those two children are:
- Left Child
- Right Child


Important rules:
- A node can have 0 children.
- A node can have 1 child.
- A node can have 2 children.
- A node cannot have more than 2 children.

"""


# General Tree vs Binary Tree

"""

General Tree	                         Binary Tree

Any number of children	                 Maximum 2 children
No left/right restriction	             Left and Right child
Hierarchical structure	                 Hierarchical structure

"""


# Full Binary Tree

"""
A Binary Tree in which every node has either 0 or 2 children. No node has exactly one child.

        A
       / \
      B   C
     / \
    D   E

"""

# Complete Binary Tree

"""
A Binary Tree in which all levels are completely filled except possibly the last level, and the last level nodes are filled from left to right.

          A
         / \
        B   C
       / \  /
      D   E F

"""

# Perfect binary tree

"""
A Binary Tree in which all internal nodes have exactly 2 children and all leaf nodes are at the same level.

        A
       / \
      B   C
     / \ / \
    D  E F  G

"""

# Skewed Binary Tree

"""
A Binary Tree in which every node has only one child, either left child or right child.

left skewed tree:

           A
          /
         B
        /
       C
      /
     D


right skewed tree

       A
        \
         B
          \
           C
            \
             D



"""
