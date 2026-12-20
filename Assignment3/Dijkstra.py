import heapq
import math

graph = {
    0: [(8, 10), (5, 5)],
    8: [(5, 2), (9, 1)],
    5: [(8, 3), (9, 9), (7, 2)],
    9: [(7, 4)],
    7: [(9, 6), (0, 7)]
}


def dijkstra(graph, source):
    dist = {node: math.inf for node in graph}
    parent = {node: None for node in graph}
    dist[source] = 0

    pq = [(0, source)]

    while pq:
        current_dist, u = heapq.heappop(pq)

        if current_dist > dist[u]:
            continue

        for v, weight in graph[u]:
            if current_dist + weight < dist[v]:
                dist[v] = current_dist + weight
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))

    return dist, parent

source = 0
distances, parents = dijkstra(graph, source)


print("Shortest Distances:")

for v in graph:
    print(f"Node {v}: {distances[v]}")

print("\nParents:")

for v in graph:
    print(f"Node {v}: {parents[v]}")