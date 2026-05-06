# Particle Graph Visualizer

A desktop application built with Python and PySide2 that models particles as graph nodes and applies classic graph algorithms — Prim's and Kruskal's — to compute and visualize Minimum Spanning Trees (MST) over a 2D plane.

---

## Features

- Add particles manually with custom origin, destination, velocity, and RGB color
- Visualize particles and their connections on an interactive 2D canvas
- Generate random point sets and find the nearest neighbor for each point
- Compute and display the **Minimum Spanning Tree** using two independent algorithms:
  - **Prim's algorithm** (rendered in blue)
  - **Kruskal's algorithm** (rendered in green)
- Sort the particle list by ID, distance, or velocity
- Search for a specific particle by ID
- Save and load particle datasets in **JSON** format
- Zoom in/out on the canvas with the mouse wheel

---

## Algorithms

### Nearest Neighbor
For each point in a randomly generated set, finds the closest other point using Euclidean distance. Connects each point to its nearest neighbor and draws the result on the canvas.

### Prim's Algorithm
Builds the MST by expanding from an initial node, always picking the minimum-weight edge that connects a visited node to an unvisited one. Uses a **min-heap** (`heapq`) for efficient edge selection — O(E log V).

### Kruskal's Algorithm
Builds the MST by sorting all edges by weight and greedily adding the shortest edge that doesn't create a cycle. Uses a **Union-Find** data structure with path compression and union by rank to detect cycles in near O(α(n)) per operation.

---

## Project Structure

```
Código/
├── main.py           ← Entry point — initializes the Qt application
├── mainwindow.py     ← Main window logic, UI event handlers, algorithm calls
├── mainwindow.ui     ← Qt Designer UI layout file
├── ui_mainwindow.py  ← Auto-generated UI code from .ui file
├── particula.py      ← Particle class with properties and JSON serialization
├── cons.py           ← Custom iterable list container for particles
└── algoritmos.py     ← Graph utility functions (random points, Euclidean distance, nearest neighbor)
```

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.7 | Core language |
| PySide2 | GUI framework (Qt5 bindings) |
| `heapq` | Priority queue for Prim's algorithm |
| `math.sqrt` | Euclidean distance calculation |
| `json` | Dataset persistence |

---

## Installation

```bash
# Clone the repository
git clone https://github.com/your-username/particle-graph-visualizer.git
cd particle-graph-visualizer/Código

# Install dependencies
pip install PySide2

# Run the application
python main.py
```

---

## How to Use

**Adding particles manually:**
1. Fill in the ID, origin (x, y), destination (x, y), velocity, and RGB color fields
2. Click **Agregar Final** or **Agregar Inicio** to add to the list
3. Click **Dibujar** to render all particles on the canvas

**Running MST algorithms:**
1. Set the number of random points using the spin box or slider
2. Go to the menu and select **Puntos** to generate and display the point cloud
3. Select **Prim** or **Kruskal** from the menu to compute and draw the MST

**Saving and loading:**
- Use **File → Guardar** to export the particle list as a `.json` file
- Use **File → Abrir** to load a previously saved dataset

---

## Data Model

Each particle stores the following attributes:

| Field | Type | Description |
|---|---|---|
| `id` | `str` | Unique identifier |
| `origen_x`, `origen_y` | `int` | Origin coordinates |
| `destino_x`, `destino_y` | `int` | Destination coordinates |
| `velocidad` | `int` | Particle velocity |
| `red`, `green`, `blue` | `int` | RGB color (0–255) |
| `distancia` | `float` | Euclidean distance from origin to destination (auto-calculated) |
