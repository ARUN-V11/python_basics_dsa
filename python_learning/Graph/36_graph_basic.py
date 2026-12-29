# Graph concepts:

"""

Graph                   -   A non-linear data structure consisting of vertices (nodes) and edges (connections).
Vertex(Node)            -	An individual element in a graph.
Edge                    -	A connection between two vertices.
Directed Graph          -	A graph where edges have a specific direction. Example: A → B.
Undirected Graph        -	A graph where edges have no direction. A ↔ B.
Weighted Graph	        -   A graph where each edge has a numerical value called weight (distance, cost, time).
Unweighted Graph        -	A graph where edges do not have specified weights.
Graph Representation	-   The method used to store a graph in a computer.

"""

# Adjacency Matrix – Definition

"""
A graph representation that uses a 2D array (matrix) to represent connections between vertices.
- 1 → Edge exists.
- 0 → Edge doesn't exist.
- Weighted graph-la 0/1 instead of edge weight values store pannalam.

"""

graph = [
    [0, 1, 1],
    [1, 0, 0],
    [1, 0, 0]
]

for row in graph:       # printing matrix
    print(row)                              # complexity : O(v²)


if graph[0][1] == 1:
    print("A is connected to B")            # complexity : O(1)

else:
    print("A is not connected to B")        # complexity : O(1)

# One note: print() output time can depend on the output size, but for DSA analysis, printing the full matrix is O(V²).


# Adjacency List:
# A graph representation where each vertex stores a list of all its directly connected neighbouring vertices.


graph = {"A":["B","C"],
         "B":["A"],
         "C":["A"]}
         
         
for Node in graph:
    print(Node," -> ",graph[Node])
    
if "B" in graph["A"]:
    print("A is connected to B")

else:
    print("A is not connected to B")        # complexity : O(v+e) , space complexity : O(v+e)


