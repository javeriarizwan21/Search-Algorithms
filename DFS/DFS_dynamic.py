# ----------------------------------------------------
# DFS with Depth Limit (late goal testing + weighted edges)
# ----------------------------------------------------

def dfs_depth_limited_weighted(graph, start, goal, depth_limit):
    """
    DFS with depth limit using LIFO stack.
    Returns path and total cost using actual edge weights.
    graph: dict of dicts {node: {neighbor: cost}}
    """
    # Each stack element: (node, path, depth, cost)
    stack = [(start, [start], 0, 0)]  # start node with 0 cost
    reached = set()

    while stack:
        node, path, depth, cost = stack.pop()  # pop top of stack
        print(f"Visiting {node} at depth {depth} with cost {cost}")

        # Late goal testing
        if node == goal:
            print(f"\nGoal '{goal}' found at depth {depth}")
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

    print(f"\nGoal '{goal}' not found within depth limit {depth_limit}")
    return None, None


# ----------------------------------------------------
# Dynamic user input for WEIGHTED graph
# ----------------------------------------------------
print("\n=== Dynamic Weighted Graph Input ===")
graph_dynamic = {}
num_nodes = int(input("Enter number of nodes: "))

for _ in range(num_nodes):
    node = input("\nEnter node name: ")
    neighbours_input = input(
        f"Enter neighbours and cost of {node} in format Neighbour:Cost (space separated), or leave blank: "
    ).split()

    # build inner dict for weighted edges
    inner_dict = {}
    for item in neighbours_input:
        if ':' in item:
            neigh, cost = item.split(':')
            inner_dict[neigh] = int(cost)
    graph_dynamic[node] = inner_dict

start_dyn = input("\nEnter start node: ")
goal_dyn = input("Enter goal node: ")
limit_dyn = int(input("Enter depth limit: "))

path, cost = dfs_depth_limited_weighted(graph_dynamic, start_dyn, goal_dyn, limit_dyn)

if path:
    print("\nFinal Path Found:", ' -> '.join(path))
    print("Final Path Cost:", cost)
else:
    print("\nNo path found within depth limit.")
