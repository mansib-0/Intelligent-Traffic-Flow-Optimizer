# Intelligent Traffic Flow Optimizer

A visual simulation tool that leverages Graph Theory to optimize traffic routing across a city network. 

## Features
- **Graph Modeling:** Represents city intersections as nodes and roads as directed edges using `NetworkX`.
- **Dynamic Routing:** Calculates the optimal path between intersections using Dijkstra's algorithm. The edge weights adapt dynamically based on real-time simulated traffic congestion.
- **Capacity Analysis:** Computes the maximum theoretical traffic flow between points using the Ford-Fulkerson algorithm.
- **Live Visualization:** Renders a color-coded traffic map using `Matplotlib` within a `Streamlit` dashboard.

## Installation

1. Clone the repository:
```bash
git clone https://github.com/mansib-0/Intelligent-Traffic-Flow-Optimizer.git
cd Intelligent-Traffic-Flow-Optimizer
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Launch the simulation dashboard:
```bash
streamlit run app.py
```
