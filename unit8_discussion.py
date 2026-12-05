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
    # Safely handle an empty graph or a starting node that does not exist in the graph.
    if not graph or start not in graph:
        return []

    # A queue (FIFO: first-in, first-out) is used so nodes are explored in the order
    # they are discovered—level by level (closest neighbors first) rather than diving
    # down a single branch to its end like Depth-First Search (DFS) does with a stack
    # or recursion.
    queue = deque([start])

    # Track visited nodes in a set so cycles or shared connections do not cause
    # duplicate visits or infinite loops.
    visited = {start}
    traversal_order = []

    while queue:
        current = queue.popleft()
        traversal_order.append(current)

        # Neighbors are added to the back of the queue so all nodes at the current
        # distance/hop level are visited before moving on to the next level outward.
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return traversal_order


def add_node(graph, node):
    """Add a new node with an empty adjacency list if it does not already exist."""
    if node not in graph:
        graph[node] = []


def add_edge(graph, source, target, bidirectional=True):
    """Add an edge (and reverse edge if undirected) between two existing or new nodes."""
    add_node(graph, source)
    add_node(graph, target)
    if target not in graph[source]:
        graph[source].append(target)
    if bidirectional and source not in graph[target]:
        graph[target].append(source)


def display_graph(graph):
    """Print each node and its adjacent neighbor list clearly."""
    if not graph:
        print("  (empty graph)")
        return
    for node, neighbors in graph.items():
        print(f"  {node} -> {neighbors}")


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

    # Adjacency list (dict mapping each node to a list of connected neighbor nodes)
    # modeling a streaming recommendation graph: nodes represent users and content/shows,
    # and edges represent connections/shared viewing links between them.
    recommendation_graph = {
        "Alex": ["Sci-Fi Hub", "Maya", "Liam"],
        "Maya": ["Alex", "Indie Docs", "Noah"],
        "Liam": ["Alex", "Action Vault", "Noah"],
        "Noah": ["Maya", "Liam", "Comedy Club"],
        "Sci-Fi Hub": ["Alex", "Comedy Club"],
        "Indie Docs": ["Maya"],
        "Action Vault": ["Liam"],
        "Comedy Club": ["Noah", "Sci-Fi Hub"],
    }

    print("Initial streaming recommendation graph (8 nodes):")
    display_graph(recommendation_graph)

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

    start_node = "Alex"
    # BFS starts at "Alex" (level 0), visits direct neighbors ("Sci-Fi Hub", "Maya",
    # "Liam" at level 1), then explores unvisited neighbors of those nodes (level 2, etc.)
    # before going deeper.
    initial_order = bfs(recommendation_graph, start_node)
    print(f"BFS traversal starting from '{start_node}': {initial_order}")

    # Add a new node ("Mystery Lounge") and connect it to "Maya" and "Comedy Club".
    add_edge(recommendation_graph, "Maya", "Mystery Lounge")
    add_edge(recommendation_graph, "Comedy Club", "Mystery Lounge")
    print("\nAdded node 'Mystery Lounge' connected to 'Maya' and 'Comedy Club':")
    display_graph(recommendation_graph)

    updated_order = bfs(recommendation_graph, start_node)
    print(f"Updated BFS traversal starting from '{start_node}': {updated_order}")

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

    # Edge Case 1: Start from a different node ("Indie Docs")
    # Explores only the nodes reachable from "Indie Docs" in breadth-first order.
    alt_start_order = bfs(recommendation_graph, "Indie Docs")
    print(f"Edge Case 1 - Start from 'Indie Docs': {alt_start_order}")

    # Edge Case 2: Disconnected component ("Archived Classics" isolated from main graph)
    # BFS only visits nodes reachable from the start node and does not cross into
    # disconnected components.
    disconnected_graph = {
        "Alex": ["Maya"],
        "Maya": ["Alex"],
        "Archived Classics": [],
    }
    disconnected_order = bfs(disconnected_graph, "Alex")
    print(f"Edge Case 2 - Disconnected graph from 'Alex': {disconnected_order}")

    # Edge Case 3: Missing start node ("NonExistentUser")
    # Safely returns an empty list instead of raising a KeyError.
    missing_start_order = bfs(recommendation_graph, "NonExistentUser")
    print(f"Edge Case 3 - Missing start node 'NonExistentUser': {missing_start_order}")

    # Edge Case 4: Empty graph
    # Safely returns an empty list when there are no nodes to traverse.
    empty_order = bfs({}, "Alex")
    print(f"Edge Case 4 - Empty graph: {empty_order}")


if __name__ == "__main__":
    main()