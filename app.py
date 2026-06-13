import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="Intelligent Traffic Flow", page_icon="🚦", layout="wide")

st.title("🚦 Intelligent Traffic Flow Optimizer")
st.write("Simulate and optimize traffic flow across a city network using Graph Theory (Dijkstra's & Max Flow algorithms).")

def create_city_graph():
    G = nx.DiGraph()
    # Add nodes (intersections)
    nodes = ['A', 'B', 'C', 'D', 'E', 'F']
    G.add_nodes_from(nodes)
    
    # Add edges (roads) with (capacity, current_traffic, travel_time)
    edges = [
        ('A', 'B', {'capacity': 100, 'traffic': np.random.randint(20, 90), 'time': 5}),
        ('A', 'C', {'capacity': 80, 'traffic': np.random.randint(10, 70), 'time': 7}),
        ('B', 'C', {'capacity': 50, 'traffic': np.random.randint(10, 40), 'time': 2}),
        ('B', 'D', {'capacity': 120, 'traffic': np.random.randint(50, 110), 'time': 8}),
        ('C', 'E', {'capacity': 90, 'traffic': np.random.randint(30, 80), 'time': 6}),
        ('D', 'E', {'capacity': 60, 'traffic': np.random.randint(20, 50), 'time': 4}),
        ('D', 'F', {'capacity': 150, 'traffic': np.random.randint(80, 140), 'time': 10}),
        ('E', 'F', {'capacity': 100, 'traffic': np.random.randint(40, 90), 'time': 5}),
    ]
    
    # Calculate congestion multiplier (weight for shortest path)
    for u, v, data in edges:
        congestion_ratio = data['traffic'] / data['capacity']
        # Dynamic travel time based on congestion
        dynamic_time = data['time'] * (1 + (congestion_ratio ** 2))
        data['weight'] = dynamic_time
        G.add_edge(u, v, **data)
        
    return G

@st.cache_data(ttl=60) # Refresh data every minute
def get_graph():
    return create_city_graph()

G = get_graph()

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("Route Planning")
    source = st.selectbox("Start Intersection", G.nodes(), index=0)
    target = st.selectbox("Destination Intersection", G.nodes(), index=5)
    
    if st.button("Find Optimal Route"):
        if source == target:
            st.warning("Start and destination are the same.")
        else:
            try:
                # Dijkstra's based on dynamic traffic weights
                path = nx.shortest_path(G, source=source, target=target, weight='weight')
                path_time = nx.shortest_path_length(G, source=source, target=target, weight='weight')
                
                st.success("Optimal Route Found!")
                st.write(f"**Path:** {' ➔ '.join(path)}")
                st.write(f"**Estimated Time:** {path_time:.1f} mins")
                
                # Max Flow
                nx.set_edge_attributes(G, nx.get_edge_attributes(G, 'capacity'), 'capacity')
                flow_value, flow_dict = nx.maximum_flow(G, source, target)
                st.info(f"**Theoretical Max Traffic Capacity:** {flow_value} vehicles/hr")
                
            except nx.NetworkXNoPath:
                st.error("No path exists between these intersections.")

with col2:
    st.subheader("Live Traffic Map")
    
    pos = {
        'A': (0, 1), 'B': (1, 2), 'C': (1, 0),
        'D': (2, 2), 'E': (2, 0), 'F': (3, 1)
    }
    
    fig, ax = plt.subplots(figsize=(8, 5))
    
    # Draw nodes
    nx.draw_networkx_nodes(G, pos, ax=ax, node_color='lightblue', node_size=700)
    nx.draw_networkx_labels(G, pos, ax=ax, font_size=12, font_weight='bold')
    
    # Draw edges with colors based on congestion
    edges = G.edges(data=True)
    edge_colors = []
    for u, v, d in edges:
        ratio = d['traffic'] / d['capacity']
        if ratio > 0.8: edge_colors.append('red')
        elif ratio > 0.5: edge_colors.append('orange')
        else: edge_colors.append('green')
        
    nx.draw_networkx_edges(G, pos, ax=ax, edge_color=edge_colors, width=2, arrowsize=20)
    
    # Edge labels
    edge_labels = {(u, v): f"{d['traffic']}/{d['capacity']}" for u, v, d in edges}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax, font_size=8)
    
    ax.axis('off')
    st.pyplot(fig)
    
    st.markdown("**Legend:** 🟢 Light Traffic | 🟠 Moderate Traffic | 🔴 Heavy Congestion")

st.markdown("---")
st.markdown("*Simulation powered by NetworkX Graph Theory algorithms & Streamlit.*")
