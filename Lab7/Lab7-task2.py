import networkx as nx
import matplotlib.pyplot as plt

def show_astar_path(G, start, goal, title):
    if not nx.has_path(G, start, goal):
        print(f"{title}:  No path between {start} and {goal}")
        return
    
    path = nx.astar_path(G, start, goal)
    print(f"{title}:  A* Path from {start} to {goal} → {path}")
    
 
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=800, font_weight='bold')
    

    path_edges = list(zip(path, path[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='green', width=3)
    
    plt.title(title)
    plt.show()


G1 = nx.path_graph(6)
show_astar_path(G1, 0, 5, "Path Graph")

G2 = nx.complete_graph(6)
show_astar_path(G2, 0, 5, "Complete Graph")

G3 = nx.cycle_graph(6)
show_astar_path(G3, 0, 3, "Cycle Graph")

G4 = nx.grid_2d_graph(3, 3)
G4 = nx.convert_node_labels_to_integers(G4)
show_astar_path(G4, 0, 8, "Grid Graph (3x3)")

G5 = nx.bull_graph()
show_astar_path(G5, 0, 4, "Bull Graph")
