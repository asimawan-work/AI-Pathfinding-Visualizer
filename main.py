import tkinter as tk

from algorithms import bfs, dfs, astar

ROWS = 20
COLS = 20

CELL_SIZE = 30

WHITE = "white"
BLACK = "black"

GREEN = "#00ff66"

BLUE = "#4da6ff"

ORANGE = "#ff9900"

PURPLE = "#cc66ff"

GRAY = "#dcdcdc"


class PathfindingApp:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "AI Pathfinding Visualizer"
        )

        self.grid = [
            [None for _ in range(COLS)]
            for _ in range(ROWS)
        ]

        self.canvas = tk.Canvas(
            root,
            width=COLS * CELL_SIZE,
            height=ROWS * CELL_SIZE
        )

        self.canvas.pack()

        self.start = None
        self.end = None

        self.mode = "start"

        self.create_grid()

        button_frame = tk.Frame(root)

        button_frame.pack(pady=10)

        tk.Button(
            button_frame,
            text="Run BFS",
            command=self.run_bfs
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            button_frame,
            text="Run DFS",
            command=self.run_dfs
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            button_frame,
            text="Run A*",
            command=self.run_astar
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            button_frame,
            text="Reset",
            command=self.reset_grid
        ).pack(side=tk.LEFT, padx=5)

    def create_grid(self):

        for row in range(ROWS):

            for col in range(COLS):

                x1 = col * CELL_SIZE
                y1 = row * CELL_SIZE

                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                rect = self.canvas.create_rectangle(
                    x1,
                    y1,
                    x2,
                    y2,
                    fill=WHITE,
                    outline=GRAY
                )

                self.grid[row][col] = {
                    "rect": rect,
                    "state": "empty"
                }

        self.canvas.bind(
            "<Button-1>",
            self.handle_click
        )

    def handle_click(self, event):

        col = event.x // CELL_SIZE
        row = event.y // CELL_SIZE

        cell = self.grid[row][col]

        if self.mode == "start":

            self.start = (row, col)

            self.canvas.itemconfig(
                cell["rect"],
                fill=ORANGE
            )

            cell["state"] = "start"

            self.mode = "end"

        elif self.mode == "end":

            self.end = (row, col)

            self.canvas.itemconfig(
                cell["rect"],
                fill=PURPLE
            )

            cell["state"] = "end"

            self.mode = "wall"

        else:

            if cell["state"] == "empty":

                self.canvas.itemconfig(
                    cell["rect"],
                    fill=BLACK
                )

                cell["state"] = "wall"

    def build_grid_data(self):

        return [
            [cell["state"] for cell in row]
            for row in self.grid
        ]

    def show_path(self, path):

        for row, col in path:

            if (
                (row, col) != self.start
                and
                (row, col) != self.end
            ):

                self.canvas.itemconfig(
                    self.grid[row][col]["rect"],
                    fill=GREEN
                )

                self.root.update()

    def run_bfs(self):

        path = bfs(
            self.build_grid_data(),
            self.start,
            self.end
        )

        self.show_path(path)

    def run_dfs(self):

        path = dfs(
            self.build_grid_data(),
            self.start,
            self.end
        )

        self.show_path(path)

    def run_astar(self):

        path = astar(
            self.build_grid_data(),
            self.start,
            self.end
        )

        self.show_path(path)

    def reset_grid(self):

        self.canvas.delete("all")

        self.start = None
        self.end = None

        self.mode = "start"

        self.create_grid()


root = tk.Tk()

app = PathfindingApp(root)

root.mainloop()