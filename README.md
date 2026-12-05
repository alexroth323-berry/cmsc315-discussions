# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explored graph traversal using Breadth-First Search (BFS) in Python with an adjacency list representation.

## Implementation Summary

- Built an adjacency list graph modeling a streaming recommendation network with users and content nodes connected by shared viewing and recommendation links.
- Implemented `bfs(graph, start)` using `collections.deque` as a FIFO queue and a `visited` set to traverse nodes level by level while preventing duplicate visits or cycles.
- Added helper functions to insert nodes and edges (`add_node`, `add_edge`) and display the graph structure (`display_graph`).
- Demonstrated BFS traversal before and after adding a new node and edges, along with edge cases including an alternate start node, a disconnected component, a missing start node, and an empty graph.

## Discussion Board Reflection

While completing this assignment, I practiced representing graphs as adjacency lists and implementing Breadth-First Search with a FIFO queue and visited set to explore nodes level by level. A key challenge was making sure traversal handled edge cases like missing start nodes, empty graphs, and disconnected components safely without raising errors or looping infinitely, which I addressed by adding early guard checks and tracking visited nodes as they were added to the queue.

Conceptually, BFS explores a graph layer by layer from the starting node using a queue, making it ideal for finding shortest paths in unweighted graphs or discovering nearby connections first, such as immediate friend or viewing recommendations. Depth-First Search (DFS), by contrast, follows a branch as far as possible before backtracking using a stack or recursion, which works well for tasks like maze solving, cycle detection, topological ordering, or exploring deep niche recommendation chains.