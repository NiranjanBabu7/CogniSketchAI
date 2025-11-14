import networkx as nx
import matplotlib.pyplot as plt
import os

def build_graph(entities, relationships):
    G = nx.Graph()
    G.add_nodes_from(entities)
    G.add_edges_from(relationships)
    return G

def visualize_graph(G, output_path="outputs/graphs/graph.png"):
    plt.figure(figsize=(12, 8))
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=2500, font_size=12, font_weight='bold', edge_color='gray')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path)
    plt.close()
    return output_path
