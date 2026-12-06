
from collections import defaultdict, deque

graph = defaultdict(set)

# Read connections
with open("input.txt") as f:
    for line in f:
        left, right = line.strip().split("-")

        a = int(left)
        graph[a]

        for value in right.split(","):
            b = int(value)
            graph[a].add(b)
            graph[b].add(a)


def bfs(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()

        for neighbour in graph[node]:
            if neighbour not in distances:
                distances[neighbour] = distances[node] + 1
                queue.append(neighbour)

    return distances


# Find the node with minimum eccentricity
best_node = None
best_distance = float("inf")

for node in graph:
    distances = bfs(node)
    eccentricity = max(distances.values())

    if eccentricity < best_distance:
        best_distance = eccentricity
        best_node = node

print("Centre light:", best_node)
print("Eccentricity:", best_distance)
