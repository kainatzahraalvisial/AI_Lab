G = {
    'A': ['B', 'E'],
    'B': ['A', 'C', 'F'],
    'C': ['B', 'D', 'G'],
    'D': ['C', 'H'],
    'E': ['A', 'F', 'I'],
    'F': ['B', 'E', 'G', 'J'],
    'G': ['C', 'F', 'H', 'K'],
    'H': ['D', 'G', 'L'],
    'I': ['E', 'J', 'M'],
    'J': ['F', 'I', 'K', 'N'],
    'K': ['G', 'J', 'L', 'O'],
    'L': ['H', 'K', 'P'],
    'M': ['I', 'N', 'Q'],
    'N': ['J', 'M', 'O', 'R'],
    'O': ['K', 'N', 'P', 'S'],
    'P': ['L', 'O', 'T'],
    'Q': ['M'],
    'R': ['N'],
    'S': ['O'],
    'T': ['P']
}

def bfs_traversal(graph, start, end):
    visited = set()
    queue = [start]
    path = []
    
    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.add(node)
            path.append(node)
            if node == end:
                return path
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
    
    return path

start = 'A'
end = 'T'
result = bfs_traversal(G, start, end)
print("BFS Path from", start, "to", end, ":", result)