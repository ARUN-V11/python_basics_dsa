#   Breadth First Search (BFS) Traversal of a Graph

"""
Given an undirected graph represented using an adjacency list and a starting vertex A, implement BFS traversal and return all vertices in the order they are visited.

Input:

graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"]
}

start = "A"


output : A B C D E F

"""

from collections import deque

graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"]
}



from collections import deque

def BFS(graph, node):

    if graph is None or node not in graph:
        return []

    queue = deque()
    visited = set()
    result = []

    queue.append(node)
    visited.add(node)

    while queue:

        current = queue.popleft()
        result.append(current)

        for neighbour in graph[current]:

            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

    return result


print(BFS(graph, "A"))

                
BFS(graph,"A")                      # complexity : O(v+e), space complexity : O(v) 


# Find path between two nodes

"""

Problem Statement:

You are given an undirected graph represented as an adjacency list, a starting node source, and a destination node destination.

Your task is to determine whether a valid path exists between the source and destination nodes.

Return True if a path exists; otherwise, return False.

Input : 

graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"]
}

source = "A"
destination = "E"

Output: True

"""

from collections import deque

def two_path(graph,start,destination):
    if not graph or start not in graph or destination not in graph:
        return False
        
    queue = deque()
    visited = set()
    
    queue.append(start)
    visited.add(start)
    
    while queue:
        current = queue.popleft()
        
        if current == destination:
            return True
            
        for neighbour in graph[current]:
            if neighbour not in visited:
                queue.append(neighbour)
                visited.add(neighbour)
    return False   
            

graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"]
}

print(two_path(graph,"A","E"))      # complexity : O(v+e), space complexity : (v)



# Number of connected components

"""

Problem: Number of Connected Components
Given an undirected graph represented using an adjacency list, find the total number of connected components.

input : 

graph = {
    0: [1],
    1: [0, 2],
    2: [1],
    3: [4],
    4: [3],
    5: []
}

output : 

3

"""

from collections import deque

def number_of_collections(graph):
    
    queue = deque()
    visited = set()
    
    count = 0
    
    for node in graph:
        if node not in visited:
            count += 1
            visited.add(node)
            queue.append(node)
            
            while queue:
                
                current = queue.popleft()
                
                for i in graph[current]:
                    if i not in visited:
                        visited.add(i)
                        queue.append(i)
                        
    return count
        
    

graph = {
    0: [1],
    1: [0, 2],
    2: [1],
    3: [4],
    4: [3],
    5: []
}

print(number_of_collections(graph))         # complexity : O(v+e) , space complexity : O(v)


# No of Island

"""
# Number of Islands – BFS

## Problem Statement

Given an `m x n` 2D grid consisting of:

- `'1'` represents land.
- `'0'` represents water.

An island is formed by connecting adjacent lands horizontally or vertically. Diagonal connections are not considered.

Your task is to return the total number of islands in the grid.

## Example 1

**Input:**
```python
grid = [
    ["1","1","0","0","0"],
    ["1","1","0","0","0"],
    ["0","0","1","0","0"],
    ["0","0","0","1","1"]
]
```

**Output:**
```python
3
```

**Explanation:**

There are 3 separate islands in the given grid.


"""

from collections import deque



def no_of_island(grid):
    
    if not grid or not grid[0]:
        return 0
        
    row = len(grid)
    col = len(grid[0])
    
    count = 0
    visited = set()
    
    queue = deque()
    
    directions = {
        (-1,0),
        (1,0),
        (0,1),
        (0,-1)
        }
        
    for i in range(row):
        for j in range(col):
            if grid[i][j] == "1" and (i,j) not in visited:
                count += 1
                visited.add((i,j))
                queue.append((i,j))
                
                
                while queue:
                    
                    rr,rc = queue.popleft()
                    
                    for r, c in directions:
                        
                        new_r = rr + r
                        new_c = rc + c
                        
                        if (0<=new_r<row and 0<=new_c<col and grid[new_r][new_c]=="1" and (new_r,new_c) not in visited):
                            visited.add((new_r,new_c))
                            queue.append((new_r,new_c))
    return count 
                
    
grid = [
    ["1","1","0","0","0"],
    ["1","1","0","0","0"],
    ["0","0","1","0","0"],
    ["0","0","0","1","1"]
]

print(no_of_island(grid))                   # complexity : O(n * m), space complexity : O(n * m)




# Cycle Detection in Undirected Graph


"""

Problem Statement:

Given an undirected graph represented using an adjacency list, determine whether the graph contains a cycle.

Return:
- True if a cycle exists.
- False if no cycle exists.

Example 1
Input:

graph = {
    0: [1, 2],
    1: [0, 2],
    2: [0, 1]
}

Output: 
True


Example 2
Input:

graph = {
    0: [1],
    1: [0, 2],
    2: [1],
    3: [4],
    4: [3],
    5: []
}

Output: 
False

"""

from collections import deque

def has_cycle(graph):
    
    visited = set()
    
    queue = deque()
    
    for node in graph:
        if node not in visited:
            visited.add(node)
            queue.append((node,-1))
            
            while queue:
                
                current, parent = queue.popleft()
                
                for neighbour in graph[current]:
                    if neighbour not in visited:
                        visited.add(neighbour)
                        queue.append((neighbour,current))
                        
                    elif parent != neighbour:
                        return True
                        
    return False
    
graph = {
    0: [1, 2],
    1: [0, 2],
    2: [0, 1]
}

print(has_cycle(graph))     # complexity : O(v+e) , space complexity : O(n)
                
                


# DFS Traversal – Return All Nodes

"""

Given an undirected graph represented using an adjacency list and a starting vertex, implement Depth First Search (DFS) using recursion.

Return all visited nodes in DFS traversal order as a list.

Example:
Input : 

graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1],
    4: [1],
    5: [2]
}

start = 0

Expected output: 

[0, 1, 3, 4, 2, 5]

"""

def dsf(graph,node,visited):
    if not graph:
        return False
        
    if node not in visited:
        visited.add(node)
        l.append(node)
            
        for child in graph[node]:
            if child not in visited:
                dsf(graph,child,visited)
                    
    return l
                

visited = set()
l = []
graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1],
    4: [1],
    5: [2]
}
print(dsf(graph,0,visited))    # complexity : O(v+e) , space complexity : O(v)



# Shortest Path in an Undirected Graph

"""

Given an undirected, unweighted graph represented using an adjacency list, find the shortest distance (minimum number of edges) between a source node and a destination node.

example:
Input

graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1],
    4: [1, 5],
    5: [2, 4]
}

source = 0
destination = 5

Output

2

"""

from collections import deque

def shortest_path(graph,start,destination):
    
    queue = deque([(start,0)])
    visited = set({start})
    
    while queue:
        
        current,distance = queue.popleft()
        
        if current == destination:
            return distance
        
        for node in graph[current]:
            if node not in visited:
                queue.append((node,distance+1))
                visited.add(node)
                
    
    return -1


graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1],
    4: [1, 5],
    5: [2, 4]
}

source = 0
destination = 5
print(shortest_path(graph,source,destination))      # complexity : O(v+e) , space complexity : O(v)









# Topological Sort – Kahn's Algorithm (BFS)

"""

Problem Statement:

Given a Directed Acyclic Graph (DAG) with V vertices and E edges, find a valid topological ordering of its vertices.

A topological ordering is a linear ordering of vertices such that for every directed edge u → v, vertex u appears before vertex v.

If the graph contains a cycle, return an empty list [].

Input:
An adjacency list representing a directed graph.

Example:

input : 

graph = {
    0: [1, 2],
    1: [3],
    2: [3],
    3: []
}

output : [0, 1, 2, 3]


"""


from collections import deque

def topological_sort(graph):
    
    
    indegree = {node : 0 for node in graph}
    
    for node in graph:
        for neighbour in graph[node]:
            indegree[neighbour] += 1
            
    result = []
    queue = deque()
    
    for node in indegree:
        if indegree[node] == 0:
            queue.append(node)
    
        
    
    while queue:
        
        current = queue.popleft()
        
        result.append(current)
        
        for node in graph[current]:
            indegree[node]-=1
            
            if indegree[node] == 0:
                queue.append(node)
                
    if len(graph) != len(result):
        return []
        
    return result
        
        

n = 4
graph = {
    0: [1, 2],
    1: [3],
    2: [3],
    3: []
}

print(topological_sort(graph));       # complexity : O(v+e) , space complexity : O(v)