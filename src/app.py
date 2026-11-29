
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

import networkx as nx

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg,
    NavigationToolbar2Tk
)

from src.project_analyzer import analyze_projects


class ChangeImpactApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Python Change Impact Analyzer")
        self.root.geometry("1250x800")
        self.root.minsize(950, 650)

        self.old_path = tk.StringVar()
        self.new_path = tk.StringVar()

        self.graph = nx.DiGraph()

        self.create_interface()

    def create_interface(self):

        # Main container
        main_frame = ttk.Frame(self.root, padding=12)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Title
        title = ttk.Label(
            main_frame,
            text="Python Change Impact Analyzer",
            font=("Arial", 19, "bold")
        )
        title.pack(pady=(0, 15))

        # Project selection section
        path_frame = ttk.LabelFrame(
            main_frame,
            text="Project Selection",
            padding=10
        )
        path_frame.pack(fill=tk.X, pady=5)

        # Old project
        ttk.Label(
            path_frame,
            text="Old Project:"
        ).grid(row=0, column=0, sticky="w", pady=5)

        ttk.Entry(
            path_frame,
            textvariable=self.old_path,
            width=85
        ).grid(row=0, column=1, padx=8, sticky="ew")

        ttk.Button(
            path_frame,
            text="Browse",
            command=self.select_old_project
        ).grid(row=0, column=2)

        # New project
        ttk.Label(
            path_frame,
            text="New Project:"
        ).grid(row=1, column=0, sticky="w", pady=5)

        ttk.Entry(
            path_frame,
            textvariable=self.new_path,
            width=85
        ).grid(row=1, column=1, padx=8, sticky="ew")

        ttk.Button(
            path_frame,
            text="Browse",
            command=self.select_new_project
        ).grid(row=1, column=2)

        path_frame.columnconfigure(1, weight=1)

        # Analyze button
        ttk.Button(
            main_frame,
            text="Analyze Projects",
            command=self.run_analysis
        ).pack(pady=12)

        # Summary section
        summary_frame = ttk.LabelFrame(
            main_frame,
            text="Analysis Summary",
            padding=10
        )
        summary_frame.pack(fill=tk.X, pady=5)

        self.summary_label = ttk.Label(
            summary_frame,
            text="Select two projects to begin analysis.",
            font=("Arial", 10)
        )
        self.summary_label.pack(anchor="w")

        # Main content area
        content = ttk.Panedwindow(
            main_frame,
            orient=tk.HORIZONTAL
        )
        content.pack(fill=tk.BOTH, expand=True, pady=10)

        # Left panel: changes
        left_frame = ttk.LabelFrame(
            content,
            text="Detected Function Changes",
            padding=8
        )

        content.add(left_frame, weight=1)

        columns = ("type", "function")

        self.tree = ttk.Treeview(
            left_frame,
            columns=columns,
            show="headings"
        )

        self.tree.heading("type", text="Change Type")
        self.tree.heading("function", text="Function")

        self.tree.column("type", width=100, anchor="center")
        self.tree.column("function", width=280)

        scrollbar = ttk.Scrollbar(
            left_frame,
            orient=tk.VERTICAL,
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True
        )

        scrollbar.pack(
            side=tk.RIGHT,
            fill=tk.Y
        )

        # Right panel: dependency graph
        graph_frame = ttk.LabelFrame(
            content,
            text="Function Dependency Graph",
            padding=8
        )

        content.add(graph_frame, weight=2)

        self.figure = Figure(
            figsize=(7, 5),
            dpi=100
        )

        self.ax = self.figure.add_subplot(111)

        self.ax.set_title("Dependency Graph")

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=graph_frame
        )

        self.canvas.get_tk_widget().pack(
            fill=tk.BOTH,
            expand=True
        )

        self.toolbar = NavigationToolbar2Tk(
            self.canvas,
            graph_frame
        )

        self.toolbar.update()

        self.canvas.draw()

        # Status bar
        self.status_label = ttk.Label(
            main_frame,
            text="Ready",
            relief=tk.SUNKEN,
            anchor="w"
        )

        self.status_label.pack(
            fill=tk.X,
            side=tk.BOTTOM,
            pady=(5, 0)
        )

    def select_old_project(self):

        path = filedialog.askdirectory(
            title="Select Old Project Directory"
        )

        if path:
            self.old_path.set(path)

    def select_new_project(self):

        path = filedialog.askdirectory(
            title="Select New Project Directory"
        )

        if path:
            self.new_path.set(path)

    def run_analysis(self):

        old_path = self.old_path.get().strip()
        new_path = self.new_path.get().strip()

        if not old_path or not new_path:

            messagebox.showwarning(
                "Missing Projects",
                "Please select both project directories."
            )

            return

        try:

            self.status_label.config(
                text="Analyzing projects..."
            )

            self.root.update_idletasks()

            result = analyze_projects(
                old_path,
                new_path
            )

            self.display_changes(result["changes"])

            self.graph = result["graph"]

            self.display_graph()

            changes = result["changes"]

            summary = (
                f"Old files: {result['old_file_count']}   |   "
                f"New files: {result['new_file_count']}   |   "
                f"Added: {len(changes['added'])}   |   "
                f"Removed: {len(changes['removed'])}   |   "
                f"Modified: {len(changes['modified'])}   |   "
                f"Unchanged: {len(changes['unchanged'])}   |   "
                f"Graph nodes: {self.graph.number_of_nodes()}   |   "
                f"Edges: {self.graph.number_of_edges()}"
            )

            self.summary_label.config(
                text=summary
            )

            self.status_label.config(
                text="Analysis completed successfully."
            )

        except Exception as error:

            self.status_label.config(
                text="Analysis failed."
            )

            messagebox.showerror(
                "Analysis Error",
                str(error)
            )

    def display_changes(self, changes):

        # Clear old results.
        for item in self.tree.get_children():
            self.tree.delete(item)

        categories = [
            ("Added", "added"),
            ("Removed", "removed"),
            ("Modified", "modified"),
            ("Unchanged", "unchanged")
        ]

        for label, key in categories:

            for function_name in changes[key]:

                self.tree.insert(
                    "",
                    tk.END,
                    values=(label, function_name)
                )

    def display_graph(self):

        self.ax.clear()

        self.ax.set_title(
            "Function Dependency Graph"
        )

        if self.graph.number_of_nodes() == 0:

            self.ax.text(
                0.5,
                0.5,
                "No function dependencies found.",
                ha="center",
                va="center",
                transform=self.ax.transAxes
            )

            self.ax.axis("off")

            self.canvas.draw()

            return

        # Calculate node positions.
        positions = nx.spring_layout(
            self.graph,
            seed=42
        )

        nx.draw_networkx(
            self.graph,
            positions,
            ax=self.ax,
            with_labels=True,
            node_size=1700,
            font_size=7,
            arrows=True,
            arrowsize=18
        )

        self.ax.axis("off")

        self.figure.tight_layout()

        self.canvas.draw()


def run_app():

    root = tk.Tk()

    app = ChangeImpactApp(root)

    root.mainloop()


if __name__ == "__main__":
    run_app()
