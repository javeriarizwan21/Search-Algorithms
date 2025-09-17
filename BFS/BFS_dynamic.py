from collections import defaultdict, deque

# Function to add edge to the graph
def add_edge(graph, u, v):
    graph[u].append(v)

# Function to calculate path cost
def path_cost(path, costs):
    total = 0
    for i in range(len(path)-1):
        total += costs.get((path[i], path[i+1]), 0)
    return total

# BFS with early goal testing
def bfs_dynamic(graph, start, goal):
    queue = deque([[start]])  # queue stores paths
    visited = set([start])

    while queue:
        path = queue.popleft()
        node = path[-1]

        # Early goal testing
        if node == goal:
            return path

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)
    return None


# ---------------- MAIN PROGRAM ----------------
graph = defaultdict(list)
costs = {}

# Ask user how many edges
num_edges = int(input("Enter number of edges: "))

print("Enter edges in format: source destination cost")
for _ in range(num_edges):
    u, v, c = input().split()
    c = int(c)
    add_edge(graph, u, v)
    costs[(u, v)] = c

start = input("Enter start node: ")
goal = input("Enter goal node: ")

path = bfs_dynamic(graph, start, goal)

if path:
    print("\nBFS Path found:", path)
    print("Path Cost:", path_cost(path, costs))
else:
    print("\nNo path found between", start, "and", goal)

