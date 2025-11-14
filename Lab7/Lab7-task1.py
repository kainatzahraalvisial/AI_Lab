def aStarAlgo(start_node, stop_node):
    open_set = set([start_node])
    closed_set = set()

    g = {}
    parents = {}

    g[start_node] = 0
    parents[start_node] = None

    while len(open_set) > 0:
        n = None
        for v in open_set:
            if n is None or g[v] + heuristic(v) < g[n] + heuristic(n):
                n = v

        if n is None:
            return None

        if n == stop_node:
            path = []
            while n is not None:
                path.append(n)
                n = parents[n]
            path.reverse()
            return path

        for (m, weight) in get_neighbors(n):
            tentative_g = g[n] + weight

            if m not in open_set and m not in closed_set:
                open_set.add(m)
                parents[m] = n
                g[m] = tentative_g

            else:
                if tentative_g < g.get(m, float('inf')):
                    g[m] = tentative_g
                    parents[m] = n
                    if m in closed_set:
                        closed_set.remove(m)
                        open_set.add(m)

        open_set.remove(n)
        closed_set.add(n)

    return None


def get_neighbors(v):
    return Graph_nodes.get(v, [])


def heuristic(n):
    H_dist = {
        'S': 8,
        'A': 8,
        'B': 4,
        'C': 3,
        'D': float('inf'),
        'E': float('inf'),
        'G': 0
    }
    return H_dist.get(n, 0)


Graph_nodes = {
    'S': [('A', 1), ('B', 5), ('C', 8)],
    'A': [('D', 3), ('E', 7), ('G', 9)],
    'B': [('G', 4)],
    'C': [('G', 5)],
    'D': [],
    'E': [],
    'G': []
}

# Example run
if __name__ == "__main__":
    path = aStarAlgo('S', 'G')
    if path:
        print("Path found:", path)
    else:
        print("Path does not exist!")
