
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import math
import textwrap

import networkx as nx

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg,
    NavigationToolbar2Tk
)

from src.project_analyzer import analyze_projects
from src.impact_analyzer import analyze_impact


class ChangeImpactApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Python Change Impact Analyzer")
        self.root.geometry("1400x900")
        self.root.minsize(1000, 650)

        self.old_path = tk.StringVar()
        self.new_path = tk.StringVar()

        self.graph = nx.DiGraph()

        self.zoom_level = 1.0
        self.base_figure_size = (12, 9)

        self.create_interface()

    # --------------------------------------------------
    # Main Interface
    # --------------------------------------------------

    def create_interface(self):

        outer_frame = ttk.Frame(self.root)
        outer_frame.pack(fill=tk.BOTH, expand=True)

        self.page_canvas = tk.Canvas(
            outer_frame,
            highlightthickness=0
        )

        page_scrollbar = ttk.Scrollbar(
            outer_frame,
            orient=tk.VERTICAL,
            command=self.page_canvas.yview
        )

        self.page_canvas.configure(
            yscrollcommand=page_scrollbar.set
        )

        page_scrollbar.pack(
            side=tk.RIGHT,
            fill=tk.Y
        )

        self.page_canvas.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True
        )

        main_frame = ttk.Frame(
            self.page_canvas,
            padding=12
        )

        self.canvas_window = self.page_canvas.create_window(
            (0, 0),
            window=main_frame,
            anchor="nw"
        )

        main_frame.bind(
            "<Configure>",
            self.update_scroll_region
        )

        self.page_canvas.bind(
            "<Configure>",
            self.resize_scrollable_content
        )

        self.page_canvas.bind_all(
            "<MouseWheel>",
            self.on_mousewheel
        )

        # Title
        title = ttk.Label(
            main_frame,
            text="Python Change Impact Analyzer",
            font=("Arial", 19, "bold")
        )

        title.pack(pady=(0, 15))

        # --------------------------------------------------
        # Project Selection
        # --------------------------------------------------

        path_frame = ttk.LabelFrame(
            main_frame,
            text="Project Selection",
            padding=10
        )

        path_frame.pack(
            fill=tk.X,
            pady=5
        )

        ttk.Label(
            path_frame,
            text="Old Project:"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            pady=5
        )

        ttk.Entry(
            path_frame,
            textvariable=self.old_path
        ).grid(
            row=0,
            column=1,
            padx=8,
            sticky="ew"
        )

        ttk.Button(
            path_frame,
            text="Browse",
            command=self.select_old_project
        ).grid(
            row=0,
            column=2
        )

        ttk.Label(
            path_frame,
            text="New Project:"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            pady=5
        )

        ttk.Entry(
            path_frame,
            textvariable=self.new_path
        ).grid(
            row=1,
            column=1,
            padx=8,
            sticky="ew"
        )

        ttk.Button(
            path_frame,
            text="Browse",
            command=self.select_new_project
        ).grid(
            row=1,
            column=2
        )

        path_frame.columnconfigure(
            1,
            weight=1
        )

        # Analyze button
        ttk.Button(
            main_frame,
            text="Analyze Projects",
            command=self.run_analysis
        ).pack(pady=12)

        # --------------------------------------------------
        # Summary
        # --------------------------------------------------

        summary_frame = ttk.LabelFrame(
            main_frame,
            text="Analysis Summary",
            padding=10
        )

        summary_frame.pack(
            fill=tk.X,
            pady=5
        )

        self.summary_label = ttk.Label(
            summary_frame,
            text="Select two projects to begin analysis.",
            font=("Arial", 10)
        )

        self.summary_label.pack(anchor="w")

        # --------------------------------------------------
        # Impact Analysis
        # --------------------------------------------------

        impact_frame = ttk.LabelFrame(
            main_frame,
            text="Impact Analysis",
            padding=10
        )

        impact_frame.pack(
            fill=tk.X,
            pady=8
        )

        # Direct Impact
        direct_frame = ttk.LabelFrame(
            impact_frame,
            text="Direct Impact",
            padding=8
        )

        direct_frame.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True,
            padx=5
        )

        self.direct_tree = ttk.Treeview(
            direct_frame,
            columns=("function",),
            show="headings",
            height=5
        )

        self.direct_tree.heading(
            "function",
            text="Directly Affected Functions"
        )

        self.direct_tree.column(
            "function",
            width=350
        )

        direct_scrollbar = ttk.Scrollbar(
            direct_frame,
            orient=tk.VERTICAL,
            command=self.direct_tree.yview
        )

        self.direct_tree.configure(
            yscrollcommand=direct_scrollbar.set
        )

        self.direct_tree.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True
        )

        direct_scrollbar.pack(
            side=tk.RIGHT,
            fill=tk.Y
        )

        # Indirect Impact
        indirect_frame = ttk.LabelFrame(
            impact_frame,
            text="Indirect Impact",
            padding=8
        )

        indirect_frame.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True,
            padx=5
        )

        self.indirect_tree = ttk.Treeview(
            indirect_frame,
            columns=("function",),
            show="headings",
            height=5
        )

        self.indirect_tree.heading(
            "function",
            text="Indirectly Affected Functions"
        )

        self.indirect_tree.column(
            "function",
            width=350
        )

        indirect_scrollbar = ttk.Scrollbar(
            indirect_frame,
            orient=tk.VERTICAL,
            command=self.indirect_tree.yview
        )

        self.indirect_tree.configure(
            yscrollcommand=indirect_scrollbar.set
        )

        self.indirect_tree.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True
        )

        indirect_scrollbar.pack(
            side=tk.RIGHT,
            fill=tk.Y
        )

        # --------------------------------------------------
        # Main Content: Changes + Graph
        # --------------------------------------------------

        content = ttk.Panedwindow(
            main_frame,
            orient=tk.HORIZONTAL
        )

        content.pack(
            fill=tk.BOTH,
            expand=True,
            pady=10
        )

        # Changes panel
        left_frame = ttk.LabelFrame(
            content,
            text="Detected Function Changes",
            padding=8
        )

        content.add(
            left_frame,
            weight=1
        )

        self.tree = ttk.Treeview(
            left_frame,
            columns=("type", "function"),
            show="headings",
            height=15
        )

        self.tree.heading(
            "type",
            text="Change Type"
        )

        self.tree.heading(
            "function",
            text="Function"
        )

        self.tree.column(
            "type",
            width=100,
            anchor="center"
        )

        self.tree.column(
            "function",
            width=280
        )

        changes_scrollbar = ttk.Scrollbar(
            left_frame,
            orient=tk.VERTICAL,
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=changes_scrollbar.set
        )

        self.tree.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True
        )

        changes_scrollbar.pack(
            side=tk.RIGHT,
            fill=tk.Y
        )

        # Graph panel
        graph_frame = ttk.LabelFrame(
            content,
            text="Function Dependency Graph",
            padding=8
        )

        content.add(
            graph_frame,
            weight=2
        )

        # Graph zoom controls
        zoom_frame = ttk.Frame(graph_frame)

        zoom_frame.pack(
            fill=tk.X,
            pady=(0, 5)
        )

        ttk.Label(
            zoom_frame,
            text="Graph Zoom:"
        ).pack(
            side=tk.LEFT,
            padx=5
        )

        ttk.Button(
            zoom_frame,
            text="+",
            width=4,
            command=self.zoom_in
        ).pack(
            side=tk.LEFT,
            padx=3
        )

        ttk.Button(
            zoom_frame,
            text="-",
            width=4,
            command=self.zoom_out
        ).pack(
            side=tk.LEFT,
            padx=3
        )

        ttk.Button(
            zoom_frame,
            text="Reset Zoom",
            command=self.reset_zoom
        ).pack(
            side=tk.LEFT,
            padx=5
        )

        self.zoom_label = ttk.Label(
            zoom_frame,
            text="100%"
        )

        self.zoom_label.pack(
            side=tk.RIGHT,
            padx=10
        )

        # Figure
        self.figure = Figure(
            figsize=self.base_figure_size,
            dpi=100
        )

        self.figure.patch.set_facecolor("white")

        self.ax = self.figure.add_subplot(111)

        self.ax.set_title(
            "Function Dependency Graph"
        )

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=graph_frame
        )

        self.canvas.get_tk_widget().pack(
            fill=tk.BOTH,
            expand=True
        )

        # Matplotlib toolbar
        self.toolbar = NavigationToolbar2Tk(
            self.canvas,
            graph_frame
        )

        self.toolbar.update()

        self.canvas.draw()

        # Mouse wheel zoom over graph
        self.canvas.mpl_connect(
            "scroll_event",
            self.on_graph_scroll
        )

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

    # --------------------------------------------------
    # Scroll Functions
    # --------------------------------------------------

    def update_scroll_region(self, event=None):

        self.page_canvas.configure(
            scrollregion=self.page_canvas.bbox("all")
        )

    def resize_scrollable_content(self, event):

        self.page_canvas.itemconfigure(
            self.canvas_window,
            width=event.width
        )

    def on_mousewheel(self, event):

        widget = self.root.winfo_containing(
            event.x_root,
            event.y_root
        )

        if widget is not None:

            widget_class = widget.winfo_class()

            if widget_class in ("Canvas",):
                return

        self.page_canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )

    # --------------------------------------------------
    # Graph Zoom Functions
    # --------------------------------------------------

    def apply_zoom(self):

        width = self.base_figure_size[0] * self.zoom_level
        height = self.base_figure_size[1] * self.zoom_level

        self.figure.set_size_inches(
            width,
            height,
            forward=True
        )

        self.zoom_label.config(
            text=f"{int(self.zoom_level * 100)}%"
        )

        self.canvas.draw_idle()

    def zoom_in(self):

        self.zoom_level = min(
            self.zoom_level * 1.2,
            3.0
        )

        self.apply_zoom()

    def zoom_out(self):

        self.zoom_level = max(
            self.zoom_level / 1.2,
            0.5
        )

        self.apply_zoom()

    def reset_zoom(self):

        self.zoom_level = 1.0

        self.apply_zoom()

    def on_graph_scroll(self, event):

        if event.button == "up":
            self.zoom_in()

        elif event.button == "down":
            self.zoom_out()

    # --------------------------------------------------
    # Project Selection
    # --------------------------------------------------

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

    # --------------------------------------------------
    # Analysis
    # --------------------------------------------------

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

            changes = result["changes"]

            self.display_changes(changes)

            self.graph = result["graph"]

            # --------------------------------------------------
            # Prepare Changed Functions
            # --------------------------------------------------

            changed_functions = changes["modified"]

            # --------------------------------------------------
            # DEBUG 1: Detected Changes
            # --------------------------------------------------

            print("\n")
            print("=" * 65)
            print("                 PROJECT ANALYSIS DEBUG")
            print("=" * 65)

            print("\n[1] DETECTED FUNCTION CHANGES")

            print("\nAdded Functions:")
            for function in changes["added"]:
                print("  +", function)

            print("\nRemoved Functions:")
            for function in changes["removed"]:
                print("  -", function)

            print("\nModified Functions:")
            for function in changes["modified"]:
                print("  *", function)

            print("\nUnchanged Functions:")
            for function in changes["unchanged"]:
                print("  =", function)

            # --------------------------------------------------
            # DEBUG 2: Graph Nodes
            # --------------------------------------------------

            print("\n[2] GRAPH NODES")

            print(
                "Total Nodes:",
                self.graph.number_of_nodes()
            )

            for node in sorted(self.graph.nodes()):
                print("  ", repr(node))

            # --------------------------------------------------
            # DEBUG 3: Graph Edges
            # --------------------------------------------------

            print("\n[3] GRAPH EDGES (Caller -> Callee)")

            print(
                "Total Edges:",
                self.graph.number_of_edges()
            )

            if self.graph.number_of_edges() == 0:

                print("  No dependency edges found.")

            else:

                for caller, callee in sorted(
                    self.graph.edges()
                ):

                    print(
                        f"  {caller} -> {callee}"
                    )

            # --------------------------------------------------
            # DEBUG 4: Changed Functions Before Filtering
            # --------------------------------------------------

            print("\n[4] CHANGED FUNCTIONS BEFORE FILTERING")

            for function in changed_functions:
                print("  ", repr(function))

            # --------------------------------------------------
            # Filter Changed Functions
            # --------------------------------------------------

            changed_functions = [
                function
                for function in changed_functions
                if function in self.graph
            ]

            # --------------------------------------------------
            # DEBUG 5: Changed Functions After Filtering
            # --------------------------------------------------

            print("\n[5] CHANGED FUNCTIONS AFTER FILTERING")

            for function in changed_functions:
                print("  ", repr(function))

            if not changed_functions:
                print(
                    "  WARNING: No added or modified functions "
                    "exist in the new dependency graph."
                )

            # --------------------------------------------------
            # DEBUG 6: Impact Analysis
            # --------------------------------------------------

            print("\n[6] IMPACT ANALYSIS")

            impact = analyze_impact(
                self.graph,
                changed_functions
            )

            print("\nChanged Functions:")
            for function in changed_functions:
                print("  ", function)

            print("\nDirect Impact:")

            if impact["direct"]:
                for function in impact["direct"]:
                    print("  ", function)
            else:
                print("  No direct impact found.")

            print("\nIndirect Impact:")

            if impact["indirect"]:
                for function in impact["indirect"]:
                    print("  ", function)
            else:
                print("  No indirect impact found.")

            print("\n" + "=" * 65)
            print("              END OF PROJECT ANALYSIS DEBUG")
            print("=" * 65 + "\n")

            # --------------------------------------------------
            # Display Impact
            # --------------------------------------------------

            self.display_impact(impact)

            # Reset zoom after each new analysis
            self.zoom_level = 1.0

            self.display_graph()

            # --------------------------------------------------
            # Summary
            # --------------------------------------------------

            summary = (
                f"Old files: {result['old_file_count']}   |   "
                f"New files: {result['new_file_count']}   |   "
                f"Added: {len(changes['added'])}   |   "
                f"Removed: {len(changes['removed'])}   |   "
                f"Modified: {len(changes['modified'])}   |   "
                f"Unchanged: {len(changes['unchanged'])}   |   "
                f"Direct Impact: {len(impact['direct'])}   |   "
                f"Indirect Impact: {len(impact['indirect'])}   |   "
                f"Graph Nodes: {self.graph.number_of_nodes()}   |   "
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

            print("\n========== ANALYSIS ERROR ==========")
            print(type(error).__name__, ":", error)
            print("====================================\n")

    # --------------------------------------------------
    # Display Changes
    # --------------------------------------------------

    def display_changes(self, changes):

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

    # --------------------------------------------------
    # Display Impact
    # --------------------------------------------------

    def display_impact(self, impact):

        for item in self.direct_tree.get_children():
            self.direct_tree.delete(item)

        for item in self.indirect_tree.get_children():
            self.indirect_tree.delete(item)

        for function_name in impact["direct"]:

            self.direct_tree.insert(
                "",
                tk.END,
                values=(function_name,)
            )

        for function_name in impact["indirect"]:

            self.indirect_tree.insert(
                "",
                tk.END,
                values=(function_name,)
            )

    # --------------------------------------------------
    # Graph Label Formatting
    # --------------------------------------------------

    def format_node_label(self, node_name, max_width=24):

        """
        Format long function names into multiple lines.
        """

        node_name = str(node_name)

        if "::" in node_name:

            file_path, function_name = node_name.split(
                "::",
                1
            )

            file_lines = textwrap.wrap(
                file_path,
                width=max_width,
                break_long_words=True,
                break_on_hyphens=False
            )

            function_lines = textwrap.wrap(
                function_name,
                width=max_width,
                break_long_words=True,
                break_on_hyphens=False
            )

            if not file_lines:
                file_lines = [file_path]

            if not function_lines:
                function_lines = [function_name]

            file_lines[-1] += "::"

            return "\n".join(
                file_lines + function_lines
            )

        return "\n".join(
            textwrap.wrap(
                node_name,
                width=max_width,
                break_long_words=True
            )
        )

    # --------------------------------------------------
    # Dynamic Graph Figure Size
    # --------------------------------------------------

    def calculate_graph_size(self):

        node_count = max(
            self.graph.number_of_nodes(),
            1
        )

        root_size = math.sqrt(node_count)

        width = max(
            12,
            min(28, 3.2 * root_size)
        )

        height = max(
            9,
            min(24, 2.7 * root_size)
        )

        return width, height

    # --------------------------------------------------
    # Display Dependency Graph
    # --------------------------------------------------

    def display_graph(self):

        self.ax.clear()

        self.ax.set_title(
            "Function Dependency Graph",
            fontsize=16,
            fontweight="bold",
            pad=25
        )

        self.ax.axis("off")

        if self.graph.number_of_nodes() == 0:

            self.ax.text(
                0.5,
                0.5,
                "No function dependencies found.",
                ha="center",
                va="center",
                fontsize=13,
                transform=self.ax.transAxes
            )

            self.base_figure_size = (12, 9)

            self.apply_zoom()
            self.figure.tight_layout()
            self.canvas.draw()

            return

        node_count = self.graph.number_of_nodes()
        edge_count = self.graph.number_of_edges()

        # Dynamic Figure Size
        self.base_figure_size = self.calculate_graph_size()

        width = self.base_figure_size[0] * self.zoom_level
        height = self.base_figure_size[1] * self.zoom_level

        self.figure.set_size_inches(
            width,
            height,
            forward=True
        )

        # Graph Layout
        optimal_k = 18.0 / math.sqrt(max(node_count, 1))

        positions = nx.spring_layout(
            self.graph,
            seed=42,
            k=optimal_k,
            iterations=300,
            scale=3.0,
            weight=None
        )

        # Format Node Labels
        labels = {
            node: self.format_node_label(
                node,
                max_width=24
            )
            for node in self.graph.nodes()
        }

        # Dynamic Node Size
        if node_count <= 15:
            node_size = 2400
            font_size = 8

        elif node_count <= 35:
            node_size = 2100
            font_size = 7

        elif node_count <= 60:
            node_size = 1700
            font_size = 6

        else:
            node_size = 1300
            font_size = 5

        # Draw Nodes
        nx.draw_networkx_nodes(
            self.graph,
            positions,
            ax=self.ax,
            node_size=node_size,
            node_color="#75B9E7",
            edgecolors="#24577A",
            linewidths=1.2,
            alpha=0.95
        )

        # Draw Directed Edges
        nx.draw_networkx_edges(
            self.graph,
            positions,
            ax=self.ax,
            arrows=True,
            arrowstyle="-|>",
            arrowsize=28,
            edge_color="#E74C3C",
            width=2.2,
            alpha=0.95,
            connectionstyle="arc3,rad=0.15",
            min_source_margin=20,
            min_target_margin=25
        )

        # Draw Labels
        nx.draw_networkx_labels(
            self.graph,
            positions,
            labels=labels,
            ax=self.ax,
            font_size=font_size,
            font_family="DejaVu Sans",
            font_weight="medium",
            font_color="#172B3A",
            verticalalignment="center",
            horizontalalignment="center",
            bbox={
                "facecolor": "white",
                "edgecolor": "none",
                "alpha": 0.82,
                "boxstyle": "round,pad=0.25"
            }
        )

        # Improve Drawing Area
        self.ax.margins(0.22)

        self.ax.set_aspect(
            "equal",
            adjustable="datalim"
        )

        self.ax.set_facecolor("#FFFFFF")
        self.figure.patch.set_facecolor("#FFFFFF")

        # Graph Information
        self.ax.text(
            0.01,
            0.01,
            f"Functions: {node_count}   |   Dependencies: {edge_count}",
            transform=self.ax.transAxes,
            fontsize=9,
            color="#555555",
            verticalalignment="bottom"
        )

        # Final Rendering
        self.figure.tight_layout(pad=3.0)

        self.zoom_label.config(
            text=f"{int(self.zoom_level * 100)}%"
        )

        self.canvas.draw_idle()


# --------------------------------------------------
# Run Application
# --------------------------------------------------

def run_app():

    root = tk.Tk()

    app = ChangeImpactApp(root)

    root.mainloop()


if __name__ == "__main__":
    run_app()
