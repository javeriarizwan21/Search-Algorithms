# -------------------------------------------
# Depth-Limited Search (DLS) – Weighted edges
# -------------------------------------------
def dls_weighted(graph, start, goal, depth_limit):
    """
    Depth-Limited Search (DFS until depth_limit).
    Returns (path, cost) if found, else None.
    """
    stack = [(start, [start], 0, 0)]  # (node, path, depth, cost)
    reached = set()

    while stack:
        node, path, depth, cost = stack.pop()

        # Late goal testing
        if node == goal:
            return path, cost

        if node not in reached:
            reached.add(node)

            if depth < depth_limit:
                # reversed for consistent DFS order
                for succ, edge_cost in reversed(list(graph.get(node, {}).items())):
                    if succ not in reached:
                        stack.append((succ,
                                      path + [succ],
                                      depth + 1,
                                      cost + edge_cost))
    return None, None


# -------------------------------------------
# Iterative Deepening Search (IDS)
# -------------------------------------------
def ids_weighted(graph, start, goal, max_depth=50):
    """
    Iterative Deepening Search calling DLS repeatedly.
    """
    depth = 0
    while depth <= max_depth:
        print(f"\n--- Trying depth limit = {depth} ---")
        path, cost = dls_weighted(graph, start, goal, depth)
        if path:
            print(f"Goal found at depth {depth}")
            return path, cost
        depth += 1
    return None, None


# -------------------------------------------
# HARDCODED GRAPH with EDGE COSTS
# -------------------------------------------
graph_hardcoded = {
    'S': {'A': 5, 'D': 6},
    'A': {'B': 3, 'C': 4},
    'B': {'C': 2, 'E': 5},
    'C': {'G': 4},
    'D': {'B': 7, 'E': 8},
    'E': {'G': 6},
    'G': {}
}

print("\n=== Hardcoded Graph IDS ===")
path_h, cost_h = ids_weighted(graph_hardcoded, 'S', 'G')
if path_h:
    print("\nFinal Path Found (Hardcoded):", ' -> '.join(path_h))
    print("Final Path Cost (Hardcoded):", cost_h)
else:
    print("\nGoal not found in hardcoded graph.")
