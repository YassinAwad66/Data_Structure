import math

graph = {
    0: [(8, 10), (5, 5)],
    8: [(5, 2), (9, 1)],
    5: [(8, 3), (9, 9), (7, 2)],
    9: [(7, 4)],
    7: [(9, 6), (0, 7)]
}


def dijkstra(graph, source):

    # Initialization
    d = {v: math.inf for v in graph}
    parent = {v: None for v in graph}

    d[source] = 0

    # Priority Queue contains all nodes
    Q = list(graph.keys())
    print(Q)

    # Algorithm
    while Q:

        # Extract minimum
        u = min(Q, key=lambda v: d[v])
        Q.remove(u)

        # For each neighbor v of u
        for v, weight in graph[u]:

            # Only consider nodes still in Q
            if v in Q:

                # Relaxation
                if d[u] + weight < d[v]:

                    d[v] = d[u] + weight

                    # Update parent
                    parent[v] = u

    return d, parent


# Run Dijkstra
source = 0

distances, parents = dijkstra(graph, source)


# Print results
print("Shortest Distances:")

for v in graph:
    print(f"Node {v}: {distances[v]}")

print("\nParents:")

for v in graph:
    print(f"Node {v}: {parents[v]}")