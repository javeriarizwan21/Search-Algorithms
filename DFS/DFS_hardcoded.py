# ----------------------------------------
# DFS with Depth Limit (late goal testing + weighted edges)
# ----------------------------------------
def dfs_depth_limited_weighted(graph, start, goal, depth_limit):
    """
    DFS with depth limit using LIFO stack.
    Returns path and total cost using actual edge weights.
    """
    # Each stack element: (node, path, depth, cost)
    stack = [(start, [start], 0, 0)]  # start node with 0 cost
    reached = set()

    while stack:
        node, path, depth, cost = stack.pop()  # pop top of stack
        print(f"Visiting {node} at depth {depth} with cost {cost}")

        # Late goal testing
        if node == goal:
            print(f"Goal '{goal}' found at depth {depth}")
            print("Path:", ' -> '.join(path))
            print("Total Path Cost:", cost)
            return path, cost

        if node not in reached:
            reached.add(node)

            # only expand children if depth limit not reached
            if depth < depth_limit:
                # reversed for DFS order
                for succ, edge_cost in reversed(list(graph.get(node, {}).items())):
                    if succ not in reached:
                        stack.append((succ,
                                      path + [succ],
                                      depth + 1,
                                      cost + edge_cost))

    print(f"Goal '{goal}' not found within depth limit {depth_limit}")
    return None, None


# ----------------------------------------
# Example Weighted Graph (your BFS graph but with weights)
# ----------------------------------------
graph_weighted = {
    'S': {'A': 5, 'D': 6},
    'A': {'B': 3, 'C': 4},
    'B': {'C': 2, 'E': 5},
    'C': {'G': 4},
    'D': {'B': 7, 'E': 8},
    'E': {'G': 6},
    'G': {}
}

print("\n=== Weighted Graph ===")
start_node = 'S'
goal_node = 'G'
depth_limit = 4  # can adjust

dfs_depth_limited_weighted(graph_weighted, start_node, goal_node, depth_limit)
