import tkinter as tk
from tkinter import messagebox
import itertools
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import random
import time
import heapq

# ------------------ GLOBAL ------------------
graph = []
points = []

# ------------------ TSP LOGIC ------------------

def calculate_cost(graph, path):
    cost = 0
    for i in range(len(path) - 1):
        cost += graph[path[i]][path[i + 1]]
    cost += graph[path[-1]][path[0]]
    return cost


def brute_force_tsp(graph):
    start = time.perf_counter()
    min_cost = float('inf')
    best_path = []

    for perm in itertools.permutations(range(len(graph))):
        cost = calculate_cost(graph, perm)
        if cost < min_cost:
            min_cost = cost
            best_path = perm

    return best_path, min_cost, time.perf_counter() - start


def greedy_tsp(graph):
    start = time.perf_counter()
    n = len(graph)
    visited = [False] * n
    path = [0]
    visited[0] = True
    cost = 0

    for _ in range(n - 1):
        last = path[-1]
        nearest = min((j for j in range(n) if not visited[j]),
                      key=lambda j: graph[last][j])
        path.append(nearest)
        visited[nearest] = True
        cost += graph[last][nearest]

    cost += graph[path[-1]][path[0]]
    return path, cost, time.perf_counter() - start


def heuristic(current, remaining, graph):
    if not remaining:
        return 0
    return min([graph[current][i] for i in remaining])


def a_star_tsp(graph):
    start = time.perf_counter()
    pq = [(0, [0])]
    best_cost = float('inf')
    best_path = []

    while pq:
        cost, path = heapq.heappop(pq)

        if len(path) == len(graph):
            total = calculate_cost(graph, path)
            if total < best_cost:
                best_cost = total
                best_path = path
            continue

        current = path[-1]
        remaining = [i for i in range(len(graph)) if i not in path]

        for nxt in remaining:
            g = cost + graph[current][nxt]
            h = heuristic(nxt, remaining, graph)
            heapq.heappush(pq, (g + h, path + [nxt]))

    return best_path, best_cost, time.perf_counter() - start


# ------------------ GRAPH DISPLAY ------------------

def show_graph(path, title):
    for widget in canvas_frame.winfo_children():
        widget.destroy()

    fig, ax = plt.subplots()

    x = [p[0] for p in points]
    y = [p[1] for p in points]

    ax.scatter(x, y, color="cyan")

    for i, (px, py) in enumerate(points):
        ax.text(px, py, str(i), color="white")

    ax.set_title(title)

    canvas = FigureCanvasTkAgg(fig, master=canvas_frame)
    canvas.draw()
    canvas.get_tk_widget().pack()

    total_cost = 0

    def animate(i):
        nonlocal total_cost
        if i < len(path):
            x1, y1 = points[path[i]]
            x2, y2 = points[path[(i + 1) % len(path)]]

            ax.plot([x1, x2], [y1, y2], color="yellow")
            total_cost += graph[path[i]][path[(i + 1) % len(path)]]

            live_cost.set(f"Live Cost: {total_cost}")
            canvas.draw()

            root.after(animation_speed.get(), lambda: animate(i + 1))

    animate(0)


# ------------------ FUNCTIONS ------------------

def generate():
    global points, graph
    try:
        n = int(entry.get())
        if n < 3:
            raise ValueError
    except:
        messagebox.showerror("Error", "Enter ≥ 3")
        return

    points = [(random.randint(0, 100), random.randint(0, 100)) for _ in range(n)]

    build_graph()
    status.set("Random graph generated ✅")


def build_graph():
    global graph
    n = len(points)
    graph = [[0]*n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            if i != j:
                graph[i][j] = int(((points[i][0]-points[j][0])**2 +
                                   (points[i][1]-points[j][1])**2)**0.5)


def build_manual_graph():
    global points

    raw = coord_box.get("1.0", tk.END).strip().split("\n")

    try:
        points = [tuple(map(int, line.split(","))) for line in raw]
        if len(points) < 3:
            raise ValueError
    except:
        messagebox.showerror("Error", "Format:\n10,20\n30,40")
        return

    build_graph()
    preview_graph()
    status.set("Manual graph built ✅")


def preview_graph():
    for widget in canvas_frame.winfo_children():
        widget.destroy()

    fig = plt.Figure(figsize=(5,4))
    ax = fig.add_subplot(111)

    x = [p[0] for p in points]
    y = [p[1] for p in points]

    ax.scatter(x, y, color="cyan")

    for i,(px,py) in enumerate(points):
        ax.text(px, py, str(i), color="white")

    ax.set_title("Graph Preview")

    canvas = FigureCanvasTkAgg(fig, master=canvas_frame)
    canvas.get_tk_widget().pack(fill="both", expand=True)
    canvas.draw()


def solve(method):
    if not graph:
        messagebox.showerror("Error", "Generate graph first")
        return

    if method == "Brute Force":
        p,c,t = brute_force_tsp(graph)
    elif method == "Greedy":
        p,c,t = greedy_tsp(graph)
    else:
        p,c,t = a_star_tsp(graph)

    result.set(f"{method} → Cost: {c} | Time: {t:.8f}s")
    show_graph(p, method)


def compare():
    if not graph:
        return

    b = brute_force_tsp(graph)
    g = greedy_tsp(graph)
    a = a_star_tsp(graph)

    result.set(
        f"Brute: {b[1]} ({b[2]:.6f}s) | T:O(n!) S:O(n!)\n"
        f"Greedy: {g[1]} ({g[2]:.6f}s) | T:O(n^2) S:O(n)\n"
        f"A*: {a[1]} ({a[2]:.6f}s) | T:O(n!) S:O(n!)"
    )


def show_comparison_chart():
    if not graph:
        messagebox.showerror("Error", "Generate graph first")
        return

    b = brute_force_tsp(graph)
    g = greedy_tsp(graph)
    a = a_star_tsp(graph)

    labels = ["Brute", "Greedy", "A*"]
    costs = [b[1], g[1], a[1]]
    times = [b[2]*1000, g[2]*1000, a[2]*1000]

    time_complexity = ["O(n!)", "O(n^2)", "O(n!)"]
    space_complexity = ["O(n!)", "O(n)", "O(n!)"]

    fig, ax1 = plt.subplots()

    bars = ax1.bar(labels, costs, alpha=0.7)
    ax1.set_ylabel("Cost")
    ax1.set_title("Algorithm Comparison (Cost, Time & Space)")

    for i, bar in enumerate(bars):
        ax1.text(bar.get_x()+bar.get_width()/2,
                 bar.get_height(),
                 f"T:{time_complexity[i]}\nS:{space_complexity[i]}",
                 ha='center')

    ax2 = ax1.twinx()
    ax2.plot(labels, times, marker='o')
    ax2.set_ylabel("Time (ms)")

    plt.show()


# ------------------ GUI ------------------

root = tk.Tk()
root.title("🧠 AI TSP Solver - Lil Bunty Edition")
root.geometry("900x650")
root.configure(bg="#1e1e2f")

tk.Label(root, text="Travelling Salesman Problem Solver",
         font=("Arial", 18, "bold"),
         fg="white", bg="#1e1e2f").pack(pady=10)

input_frame = tk.Frame(root, bg="#2c2c3c")
input_frame.pack(pady=10)

tk.Label(input_frame, text="Cities:", fg="white", bg="#2c2c3c").grid(row=0, column=0)
entry = tk.Entry(input_frame)
entry.grid(row=0, column=1)

tk.Button(input_frame, text="Generate Graph",
          bg="#4CAF50", fg="white",
          command=generate).grid(row=0, column=2, padx=10)

tk.Label(root, text="Manual Coordinates (x,y):",
         fg="white", bg="#1e1e2f").pack()

coord_box = tk.Text(root, height=4, width=30)
coord_box.pack()

tk.Button(root, text="Build Graph from Input",
          bg="#00adb5", fg="white",
          command=build_manual_graph).pack(pady=5)

btn_frame = tk.Frame(root, bg="#1e1e2f")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Brute Force", bg="#ff6b6b", width=15,
          command=lambda: solve("Brute Force")).grid(row=0, column=0, padx=5)

tk.Button(btn_frame, text="Greedy", bg="#ffd93d", width=15,
          command=lambda: solve("Greedy")).grid(row=0, column=1, padx=5)

tk.Button(btn_frame, text="A*", bg="#6bcB77", width=15,
          command=lambda: solve("A*")).grid(row=0, column=2, padx=5)

tk.Button(btn_frame, text="Compare", bg="#4d96ff", width=15,
          command=compare).grid(row=0, column=3, padx=5)

tk.Button(btn_frame, text="Comparison Graph", bg="#9b59b6", width=18,
          command=show_comparison_chart).grid(row=1, column=1, pady=10)

tk.Label(root, text="Animation Speed (ms):",
         fg="white", bg="#1e1e2f").pack()

animation_speed = tk.IntVar(value=500)

tk.Scale(root, from_=100, to=2000,
         orient="horizontal",
         variable=animation_speed,
         bg="#1e1e2f", fg="white").pack()

status = tk.StringVar()
result = tk.StringVar()
live_cost = tk.StringVar()

tk.Label(root, textvariable=status, fg="lightgreen", bg="#1e1e2f").pack()
tk.Label(root, textvariable=result, fg="white", bg="#1e1e2f").pack()
tk.Label(root, textvariable=live_cost, fg="cyan", bg="#1e1e2f").pack()

canvas_frame = tk.Frame(root, bg="black")
canvas_frame.pack(fill="both", expand=True)

root.mainloop()