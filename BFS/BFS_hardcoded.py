from collections import deque

# Hardcoded graph (edges only, ignoring costs for BFS)
graph = {
    'S': ['A', 'D'],
    'A': ['B', 'C'],
    'B': ['C', 'E'],
    'C': ['G'],
    'D': ['B', 'E'],
    'E': ['G'],
    'G': []
}

# Edge costs from the image
costs = {
    ('S', 'A'): 3,
    ('S', 'D'): 2,
    ('A', 'B'): 5,
    ('A', 'C'): 10,
    ('B', 'C'): 2,
    ('B', 'E'): 1,
    ('C', 'G'): 4,
    ('D', 'B'): 1,
    ('D', 'E'): 4,
    ('E', 'G'): 3
}

def bfs_early_goal(graph, start, goal):
    queue = deque([[start]])  # queue holds paths
    visited = set([start])

    while queue:
        path = queue.popleft()  # get the first path
        node = path[-1]         # current node

        # Early goal testing
        if node == goal:
            return path

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)

    return None  # if no path found

def path_cost(path, costs):
    total = 0
    for i in range(len(path)-1):
        total += costs[(path[i], path[i+1])]
    return total

# Driver
path = bfs_early_goal(graph, 'S', 'G')
print("BFS Path (hardcoded):", path)

if path:
    print("Path Cost:", path_cost(path, costs))
