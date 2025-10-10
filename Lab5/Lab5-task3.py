import networkx as nx
G = nx.Graph()

G.add_edge(5, 8)
G.add_edge(5, 4)
G.add_edge(5, 7)
G.add_edge(8, 2)
G.add_edge(4, 3)
G.add_edge(4, 1)
G.add_edge(7, 6)
G.add_edge(6, 9)

dfs_order = list(nx.dfs_preorder_nodes(G, source=5))

print(dfs_order)