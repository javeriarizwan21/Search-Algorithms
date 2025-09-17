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
# Dynamic graph input
# -------------------------------------------
print("\n=== Dynamic Weighted Graph Input ===")
graph_dynamic = {}
num_nodes = int(input("Enter number of nodes: "))

for _ in range(num_nodes):
    node = input("\nEnter node name: ")
    neighbours_input = input(
        f"Enter neighbours and cost of {node} (Neighbour:Cost space separated): "
    ).split()

    inner_dict = {}
    for item in neighbours_input:
        if ':' in item:
            neigh, cost = item.split(':')
            inner_dict[neigh] = int(cost)
    graph_dynamic[node] = inner_dict

start_dyn = input("\nEnter start node: ")
goal_dyn = input("Enter goal node: ")

# run IDS
path, cost = ids_weighted(graph_dynamic, start_dyn, goal_dyn)

if path:
    print("\nFinal Path Found:", ' -> '.join(path))
    print("Final Path Cost:", cost)
else:
    print("\nGoal not found up to max depth.")
