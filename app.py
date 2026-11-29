
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

from metric_dimension import (
    find_metric_dimension,
    get_distance_vector,
    is_resolving_set
)

st.set_page_config(
    page_title="Graph Landmark Analyzer",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Graph Landmark Analyzer")
st.subheader("An Interactive Tool for Exploring Metric Dimension")

st.write(
    "Explore how selected landmarks uniquely identify "
    "vertices in a graph using shortest-path distances."
)

# Sidebar
st.sidebar.header("Graph Configuration")

graph_type = st.sidebar.selectbox(
    "Select Graph Type",
    ["Cycle Graph", "Path Graph", "Complete Graph"]
)

n = st.sidebar.slider(
    "Number of vertices",
    min_value=3,
    max_value=10,
    value=5
)

# Create graph
if graph_type == "Cycle Graph":
    G = nx.cycle_graph(n)

elif graph_type == "Path Graph":
    G = nx.path_graph(n)

else:
    G = nx.complete_graph(n)

# Calculate metric dimension
minimum_landmarks, dimension = find_metric_dimension(G)

st.header("1. Graph Visualization")

fig, ax = plt.subplots(figsize=(8, 5))

if graph_type == "Path Graph":
    pos = nx.spring_layout(G, seed=42)
else:
    pos = nx.circular_layout(G)

node_colors = [
    "orange" if node in minimum_landmarks else "skyblue"
    for node in G.nodes()
]

nx.draw(
    G,
    pos,
    ax=ax,
    with_labels=True,
    node_color=node_colors,
    node_size=1000,
    font_size=12,
    font_weight="bold",
    edge_color="gray"
)

ax.set_title("Orange = Selected Landmarks")
st.pyplot(fig)
plt.close(fig)

# Results
st.header("2. Metric Dimension Results")

col1, col2, col3 = st.columns(3)

col1.metric("Number of Vertices", G.number_of_nodes())
col2.metric("Metric Dimension", dimension)
col3.metric("Minimum Landmarks", len(minimum_landmarks))

st.write("**Selected landmarks:**", minimum_landmarks)

# Distance vectors
st.header("3. Distance Vector Analysis")

landmarks = minimum_landmarks

results = []

for node in G.nodes():
    vector = get_distance_vector(G, node, landmarks)

    results.append({
        "Node": node,
        "Distance Vector": str(vector)
    })

st.dataframe(results, use_container_width=True)

# Verification
st.header("4. Resolving Set Verification")

if is_resolving_set(G, landmarks):
    st.success(
        "All vertices are uniquely identifiable. "
        "The selected landmarks form a resolving set."
    )
else:
    st.error("Some vertices have identical distance vectors.")

st.info(
    f"The minimum metric dimension of this graph is {dimension}."
)

st.caption(
    "Graph Landmark Analyzer | Metric Dimension Exploration"
)
