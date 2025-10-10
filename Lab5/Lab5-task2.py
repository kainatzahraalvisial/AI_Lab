class Graph:
    def __init__(self, nodes=None, edges=None):
        """Initialize a graph object.
        Args:
            nodes:  Iterator of nodes. Each node is an object.
            edges:  Iterator of edges. Each edge is a tuple of 2 nodes.
        """
        self.nodes, self.adj = [], {}
        if nodes != None:
            self.add_nodes_from(nodes)
        if edges != None:
            self.add_edges_from(edges)

    def add_node(self, n):
        if n not in self.nodes:
            self.nodes.append(n)
            self.adj[n] = []

    def add_nodes_from(self, nodes):
        for n in nodes:
            self.add_node(n)

    def add_edges_from(self, edges):
        for edge in edges:
            self.add_edge(*edge)

    def add_edge(self, u, v):   # undirected unweighted graph
        self.adj[u] = self.adj.get(u, []) + [v]
        self.adj[v] = self.adj.get(v, []) + [u]

class DGraph(Graph):
    def add_edge(self, u, v):
        self.adj[u] = self.adj.get(u, []) + [v]

class WGraph(Graph):
    def __init__(self, nodes=None, edges=None):
       
        self.nodes, self.adj, self.weight = [], {}, {}
        if nodes != None:
            self.add_nodes_from(nodes)
        if edges != None:
            self.add_edges_from(edges)

    def add_edge(self, u, v, w):
        self.adj[u] = self.adj.get(u, []) + [v]
        self.adj[v] = self.adj.get(v, []) + [u]
        self.weight[(u,v)] = w
        self.weight[(v,u)] = w

    def get_weight(self, u, v):
        return self.weight.get((u, v), None)

    def add_edges_from(self, edges):
        for u, v, w in edges:
            self.add_edge(u, v, w)

class DWGraph(WGraph):
    def add_edge(self, u, v, w):
        self.adj[u] = self.adj.get(u, []) + [v]
        self.weight[(u,v)] = w

def find_path(graph, start, end, path=[], current_cost=0):
    path = path + [start]  
    if start == end:
        return path, current_cost
    
    if start not in graph.adj:
        return None, 0
    
    min_path = None
    min_cost = float('inf')
    
    for node in graph.adj[start]:
        if node not in path:  
            edge_cost = graph.get_weight(start, node)
            newpath, newcost = find_path(graph, node, end, path, current_cost + edge_cost)
            if newpath and newcost < min_cost:
                min_path = newpath
                min_cost = newcost
    
    if min_path:
        return min_path, min_cost
    else:
        return None, 0

if __name__ == "__main__":
    nodes = ['A', 'B', 'C', 'D', 'E', 'F']
    edges = [
        ('A', 'B', 2),
        ('A', 'C', 1),
        ('B', 'C', 2),
        ('B', 'D', 5),
        ('C', 'D', 1),
        ('C', 'F', 3),
        ('D', 'C', 1),
        ('D', 'E', 4),
        ('E', 'F', 3),
        ('F', 'C', 1),
        ('F', 'E', 2)
    ]
    
    g = DWGraph(nodes, edges)
    
    start = 'A'
    end = 'E'
    path, cost = find_path(g, start, end)
    
    print("Path:", path)
    print("Cost:", cost)
    
    
    
    
    
    
    