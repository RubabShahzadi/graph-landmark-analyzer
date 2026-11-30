# Graph Landmark Analyzer

An interactive Python application for exploring **Metric Dimension, Resolving Sets, and Distance-Based Vertex Identification in Graphs** using NetworkX and Streamlit.

<p align="center">
  <strong>Explore Graphs • Identify Landmarks • Analyze Distance Vectors</strong>
</p>

## Overview

Metric Dimension is a graph-theoretic concept that determines the minimum number of vertices required to uniquely identify every vertex in a graph using shortest-path distances.

In a connected graph, a selected vertex is called a **landmark**. The distances from a vertex to a selected set of landmarks form its **distance vector**.

A set of landmarks is called a **resolving set** if every vertex in the graph has a unique distance vector. The minimum cardinality of such a set is known as the **metric dimension** of the graph.

The Graph Landmark Analyzer provides an interactive way to understand and experiment with this concept through graph visualization and computational analysis.

## Objectives

- Understand the concept of metric dimension through practical examples.
- Identify minimum resolving sets in different graph structures.
- Calculate shortest-path distances between vertices.
- Generate and analyze distance vectors.
- Visualize how landmark selection uniquely identifies graph vertices.

## Features

- **Interactive Graph Visualization:** Explore different graph structures visually.
- **Metric Dimension Calculation:** Find a minimum resolving set using computational search.
- **Landmark Identification:** Determine the vertices required to distinguish all other vertices.
- **Distance Vector Analysis:** Calculate and display each vertex's distance vector.
- **Resolving Set Verification:** Verify whether the selected landmarks uniquely identify every vertex.
- **Multiple Graph Types:** Experiment with cycle, path, and complete graphs.
- **Adjustable Graph Size:** Explore graphs with different numbers of vertices.

## Mathematical Background

Let \(G=(V,E)\) be a connected graph, where:

- \(V\) represents the set of vertices.
- \(E\) represents the set of edges.
- \(S=\{s_1,s_2,\ldots,s_k\}\) is a selected set of landmarks.

The distance vector of a vertex \(v\) with respect to \(S\) is:

\[
r(v|S)=(d(v,s_1),d(v,s_2),\ldots,d(v,s_k))
\]

where \(d(v,s_i)\) represents the shortest-path distance between vertices \(v\) and \(s_i\).

A set \(S\) is a resolving set if:

\[
r(u|S)\neq r(v|S)
\]

for every pair of distinct vertices \(u,v\in V\).

The metric dimension is defined as:

\[
\dim(G)=\min\{|S|:S\text{ is a resolving set of }G\}
\]

In simple terms, metric dimension tells us the minimum number of landmarks needed to uniquely identify every vertex in a graph.

## Example: Cycle Graph C5

Consider a cycle graph with five vertices:

\[
A-B-C-D-E-A
\]

If we select only vertex A as a landmark:

| Vertex | Distance from A |
|---|---:|
| A | 0 |
| B | 1 |
| C | 2 |
| D | 2 |
| E | 1 |

Some vertices have identical distances, so one landmark is insufficient.

Now, select A and B as landmarks:

| Vertex | Distance from A | Distance from B | Distance Vector |
|---|---:|---:|---|
| A | 0 | 1 | (0, 1) |
| B | 1 | 0 | (1, 0) |
| C | 2 | 1 | (2, 1) |
| D | 2 | 2 | (2, 2) |
| E | 1 | 2 | (1, 2) |

All five vertices now have unique distance vectors.

Therefore:

\[
\boxed{\dim(C_5)=2}
\]

This example demonstrates how selecting appropriate landmarks enables unique vertex identification.

## Supported Graph Types and Results

The application currently supports the following graph structures:

| Graph | Description | Metric Dimension |
|---|---|---:|
| Cycle Graph (C5) | Five vertices connected in a cycle | 2 |
| Path Graph (P5) | Five vertices connected in a path | 1 |
| Complete Graph (K5) | Every pair of distinct vertices is connected | 4 |

These examples demonstrate how graph structure influences metric dimension.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| NetworkX | Graph creation and shortest-path calculations |
| Streamlit | Interactive web application |
| Matplotlib | Graph visualization |
| itertools | Generating landmark combinations |

## Project Structure

```text
graph-landmark-analyzer/
│
├── app.py                  # Streamlit application
├── metric_dimension.py     # Metric dimension algorithms
├── test_metric_dimension.py # Algorithm tests
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
└── LICENSE                 # MIT License
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/RubabShahzadi/graph-landmark-analyzer.git
```

### 2. Navigate to the Project Directory

```bash
cd graph-landmark-analyzer
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Running Tests

The project includes automated tests for metric dimension calculations on cycle, path, and complete graphs.

Run the tests using:

```bash
python -m unittest test_metric_dimension.py
```

The tests verify the expected metric dimensions:

- Cycle Graph C5: 2
- Path Graph P5: 1
- Complete Graph K5: 4

## How It Works

The application follows these main steps:

1. **Graph Creation:** Generate a selected graph structure.
2. **Landmark Selection:** Search for possible combinations of landmark vertices.
3. **Shortest-Path Calculation:** Calculate distances from each vertex to the selected landmarks.
4. **Distance Vector Generation:** Construct a distance vector for every vertex.
5. **Resolving Set Verification:** Check whether all vertices have unique distance vectors.
6. **Metric Dimension Calculation:** Identify the smallest resolving set.

The implementation uses a brute-force search approach, examining landmark combinations in increasing order of size until a resolving set is found.

## Limitations

- The current implementation focuses on small graph structures.
- The brute-force search approach can become computationally expensive as the number of vertices increases.
- The application currently provides predefined graph types: cycle, path, and complete graphs.
- The implementation is intended for educational exploration and experimentation rather than large-scale graph analysis.

## Future Improvements

Potential directions for extending this project include:

- Supporting user-defined graph structures.
- Exploring more efficient algorithms for finding resolving sets.
- Extending analysis to additional graph families.
- Investigating distance-based graph representations for potential applications in machine learning and graph analysis.

These are possible future directions, not claims of completed functionality.

## Live Application

**Try the interactive application:**

https://graph-landmark-analyzer.streamlit.app/

## Source Code

**GitHub Repository:**

https://github.com/RubabShahzadi/graph-landmark-analyzer

## Motivation

This project was developed as a practical exploration of the mathematical concept of metric dimension and resolving sets in graph theory.

It aims to make the relationship between graph structure, landmark selection, shortest-path distances, and unique vertex identification easier to understand through interactive visualization and computational experimentation.

## Author

**Rubab Shahzadi**

Computer Science Graduate | Software Developer | AI/ML Enthusiast

- GitHub: https://github.com/RubabShahzadi
- LinkedIn: https://linkedin.com/in/rubab-shahzadi-dev

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
