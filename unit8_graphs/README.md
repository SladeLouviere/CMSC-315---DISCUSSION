# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

<!-- Relection -->
While completing this assignment, I learned how graphs are structured using adjacency lists and how BFS traverses a graph using a queue. I also learned the importance of using a set to track visited nodes and prevent duplicate visits. Understanding how dictionaries, lists, sets, and queues work together helped me better understand how different data structures support graph algorithms. 

One challenge I encountered was understanding why BFS uses a queue instead of a list or stack and why the visited set needs to be updated when a node is added to the queue. I also encountered a coding error when I used the append() method on a set instead of add(). By reviewing the error messages and correcting my code, I developed a better understanding of Python's data structures.

Conceptually, BFS explores a graph level by level, while DFS explores one path as far as possible before backtracking. BFS is useful for finding the shortest path in an unweighted graph, such as finding the fewest connections between people in a social network. DFS is useful for exploring mazes, analyzing dependencies, and detecting cycles in graphs. Both algorithms are valuable depending on the problem being solved.
Implementation:

<!-- Implementation -->
For my code implementation, I created a graph using a Python dictionary as an adjacency list, with each node representing a location and its connected neighbors. I implemented BFS using a deque as a queue to maintain FIFO traversal order and a set to track visited nodes and prevent duplicates. I tested the implementation with a different starting node, a disconnected graph, and a single-node graph to verify that the algorithm handled different scenarios correctly.