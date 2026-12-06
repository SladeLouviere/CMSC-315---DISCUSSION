"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    
    visited = set()
    queue = deque([start])
    result = []
     
    if start not in graph:
        return result

    visited.add(start)   # Maek start as visited

    while len(queue) > 0:
        # Remove the first node added to the queue.
        # A queue follows FIFO (First In, First Out),
        # which allows BFS to explore nodes level by level.
        node = queue.popleft()
        result.append(node)

        for neighbor in graph[node]:
            # Only visit nodes we haven't already visited.
            if neighbor not in visited:
                visited.add(neighbor)
                # Add neighbors to the queue so they can be
                # explored after the current level is processed.
                queue.append(neighbor)

    return result


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")
    print("TODO: Create and display a graph.")

    graph = {
        # A is connected to B and C
        'A': ['B', 'C'],

        # B is connected to A, D and E
        'B': ['A', 'D', 'E'],

        # C is connected to A and F
        'C': ['A', 'F'],

        # D is connected to B and E
        'D': ['B', 'E'],

        # E is connected to B, D and F
        'E': ['B', 'D', 'F'],

        # F is connected to C and E
        'F': ['C', 'E']
        }

    # Display the graph structure
    for node, neighbors in graph.items():
        print(f"{node} -> {neighbors}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    print("TODO: Perform and explain BFS traversal.")

    # Select starting node
    start = 'A'

    # Perform BFS
    traversal = bfs(graph, start)

    # Display traversal order
    print("BFS Traversal:", traversal)


    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")


    # EDGE CASE 1: Start BFS from node C instead of A.
    # BFS should visit C first, followed by its neighbors.
    # The traversal order changes because we selected a different starting node.

    start_node = 'C'
    traversal = bfs(graph, start_node)

    print("\nStarting from C:", traversal)

    # EDGE CASE 2: Create a disconnected graph.
    # X, Y and Z are connected, but W is completely separate.
    # BFS should only visit nodes reachable from the starting node.

    disconnected_graph = {
        'X': ['Y'],
        'Y': ['X', 'Z'],
        'Z': ['Y'],
        'W': []
    }

    traversal = bfs(disconnected_graph, 'X')

    print("\nDisconnected graph:", traversal)

    # EDGE CASE 3: Create a graph containing only one node.
    # There are no neighbors to visit.
    # BFS should simply return the starting node.

    single_node_graph = {
        'A': []
    }

    traversal = bfs(single_node_graph, 'A')

    print("\nSingle node graph:", traversal)

if __name__ == "__main__":
    main()