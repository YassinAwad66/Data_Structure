graph = {
    'Ali': ['Sara', 'Omar'],
    'Sara': ['Ali', 'Mona'],
    'Omar': ['Ali', 'Mona', 'Hana'],
    'Mona': ['Sara', 'Omar', 'Youssef'],
    'Hana': ['Omar'],
    'Youssef': ['Mona'],
    'Ziad': []
}

start = input("Enter the starting node: ")
end = input("Enter the ending node: ")

def second_connection(graph, start, end):

    queue = [(start, 0)]
    visited = {start}
    result = []

    while queue:
        current_node, distance = queue.pop(0)

        if distance == 2:
            break

        if current_node not in visited:
            visited.add(current_node)

        for neighbor in graph[current_node]:
            distance = distance + 1
            queue.append((neighbor, distance + 1))
            result.append((neighbor, distance + 1))

    return result

print(second_connection(graph, start, end))