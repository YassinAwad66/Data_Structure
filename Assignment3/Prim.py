import heapq

def prim(graph,start):
    visited=set()
    pq=[(0,start)]
    mst_cost=0
    mst_edges=[]

    while pq:
        weight,current=heapq.heappop(pq)
        if current in visited:
            continue
        visited.add(current)
        mst_cost+=weight
        if weight!=0:
            mst_edges.append((weight,current))
        for neighbor,weight in graph[current]:
            if neighbor not in visited:
                heapq.heappush(pq,(weight,neighbor))
    return mst_edges,mst_cost


graph = {
    'A': [('B', 2), ('D', 6)],
    'B': [('A', 2), ('C', 3), ('D', 8), ('E', 5)],
    'C': [('B', 3), ('E', 7)],
    'D': [('A', 6), ('B', 8), ('E', 9)],
    'E': [('B', 5), ('C', 7), ('D', 9)]
}

edges, cost = prim(graph, 'A')

print("Edges in MST:")
for edge in edges:
    print(edge)

print("Total Cost =", cost)