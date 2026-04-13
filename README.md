🧠 AI-Based Travelling Salesman Problem Solver
📌 Overview

This project is an interactive AI application that solves the Travelling Salesman Problem (TSP) using multiple algorithms and compares their performance.

It allows users to:

Generate random city graphs 🎲
Input custom coordinates ✍️
Visualize paths dynamically 🎬
Compare algorithms based on cost, time, and complexity 📊
🚀 Features
🎨 Graphical User Interface (GUI) using Tkinter
📥 Manual + Random Input Support
🧠 Implementation of:
Brute Force
Greedy Algorithm
A* Algorithm
🎬 Animated Path Visualization
📊 Comparison Graph (Cost + Time + Complexity)
⚡ High precision timing using time.perf_counter()
🖼️ Screenshots

APPLICATION INTERFACE
<img width="937" height="1274" alt="Screenshot 2026-04-13 120338" src="https://github.com/user-attachments/assets/28551520-e9ff-4507-83fb-00d9c1536e44" />

COMPARISON GRAPH 
<img width="942" height="771" alt="Screenshot 2026-04-13 113911" src="https://github.com/user-attachments/assets/225d47c6-0984-4fcb-bc8a-c7556d873f27" />

⚙️ Algorithms Implemented
🔴 Brute Force
Tries all permutations
Guarantees optimal solution
Very slow for large inputs
🟡 Greedy Algorithm
Chooses nearest neighbor
Fast but may produce suboptimal results
🟢 A* Algorithm
Uses heuristic-based search
Combines:
Actual cost → g(n)
Estimated cost → h(n)
Efficient and often optimal
📊 Complexity Analysis
Algorithm	Time Complexity	Space Complexity
Brute Force	O(n!)	O(n!)
Greedy	O(n²)	O(n)
A*	O(n!)	O(n!)
🧪 Sample Input
10,10
100,10
20,90
90,90
50,50
10,95
🖥️ How to Run
1. Clone the repository
git clone https://github.com/your-username/tsp-ai-solver.git
cd tsp-ai-solver
2. Install dependencies
pip install matplotlib
3. Run the application
python app.py
📈 Output
Displays shortest path
Shows cost and execution time
Visualizes route dynamically
Generates comparison graphs
🎯 Key Insights
Greedy is fast but not always optimal
Brute Force guarantees optimal solution but is inefficient
A* provides a balance between efficiency and optimality
🧠 AI Concepts Used
Search Algorithms
Heuristic Functions
Optimization Techniques
🔮 Future Scope
Genetic Algorithms
Ant Colony Optimization
Real-world map integration
