import tkinter as tk
from tkinter import messagebox
import random

from grid import create_grid, ROWS, COLS, count_stats
from ai_logic import find_best_position
from utils import generate_container_name

#  COLORS
BG_COLOR = "#14213D"
CARD_COLOR = "#FFFFFF"
ACCENT = "#FCA311"
FREE_COLOR = "#2EC4B6"
OCCUPIED_COLOR = "#E71D36"
TEXT_COLOR = "#FFFFFF"

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Container Dashboard")
        self.root.configure(bg=BG_COLOR)

        self.grid_data = create_grid()
        self.buttons = []
        self.remove_mode = False

        self.build_ui()

    def build_ui(self):
        #  Title
        title = tk.Label(self.root,
                         text="🚢 Smart Container Dashboard",
                         font=("Arial", 18, "bold"),
                         bg=BG_COLOR,
                         fg=TEXT_COLOR)
        title.grid(row=0, column=0, columnspan=COLS, pady=15)

        # Dashboard Cards
        self.total_label = self.create_card("Total", 1, 0)
        self.occupied_label = self.create_card("Occupied", 1, 2, "#E71D36")
        self.free_label = self.create_card("Free", 1, 4, "#2EC4B6")

        # Grid Frame (fond blanc)
        grid_frame = tk.Frame(self.root, bg=CARD_COLOR)
        grid_frame.grid(row=2, column=0, columnspan=COLS, pady=10)

        for i in range(ROWS):
            row_btn = []
            for j in range(COLS):
                btn = tk.Button(grid_frame,
                                text="Free",
                                bg=FREE_COLOR,
                                fg="white",
                                width=10,
                                height=3,
                                relief="flat",
                                font=("Arial", 10, "bold"),
                                command=lambda x=i, y=j: self.click_cell(x, y))
                btn.grid(row=i, column=j, padx=4, pady=4)
                row_btn.append(btn)
            self.buttons.append(row_btn)

        # Buttons
        btn_frame = tk.Frame(self.root, bg=BG_COLOR)
        btn_frame.grid(row=3, column=0, columnspan=COLS, pady=15)

        self.create_button(btn_frame, "📊 Stats", self.show_stats, 0)
        self.create_button(btn_frame, "🎬 Simulation", self.simulate, 1)    

        self.update_dashboard()

    #  Card design
    def create_card(self, text, row, col, color=ACCENT):
        frame = tk.Frame(self.root, bg=color, padx=10, pady=10)
        frame.grid(row=row, column=col, columnspan=2, padx=10, pady=5)

        label = tk.Label(frame,
                         text=f"{text}: 0",
                         font=("Arial", 12, "bold"),
                         bg=color,
                         fg="white")
        label.pack()

        return label

    # Button style
    def create_button(self, parent, text, command, col):
        btn = tk.Button(parent,
                        text=text,
                        command=command,
                        bg=ACCENT,
                        fg="black",
                        font=("Arial", 10, "bold"),
                        width=15,
                        relief="flat")
        btn.grid(row=0, column=col, padx=10)

    #  Update dashboard
    def update_dashboard(self):
        total, occupied, free = count_stats(self.grid_data)

        self.total_label.config(text=f"Total: {total}")
        self.occupied_label.config(text=f"Occupied: {occupied}")
        self.free_label.config(text=f"Free: {free}")

    #  Remove
    # def click_cell(self, i, j):
    #     if self.remove_mode:
    #         if self.grid_data[i][j] != "":
    #             self.grid_data[i][j] = ""
    #             self.buttons[i][j].config(text="Free", bg=FREE_COLOR)
    #             self.update_dashboard()
    #         else:
    #             messagebox.showinfo("Info", "Already empty")
    #         self.remove_mode = False

    # #  IA placement
    # def auto_add(self):
    #     pos = find_best_position(self.grid_data)

    #     if pos:
    #         i, j = pos
    #         name = generate_container_name(i, j)
    #         self.grid_data[i][j] = name
    #         self.buttons[i][j].config(text=name, bg=OCCUPIED_COLOR)
    #         self.update_dashboard()
    #     else:
    #         messagebox.showwarning("Full", "Port is full")

    # def enable_remove(self):
    #     self.remove_mode = True
    #     messagebox.showinfo("Mode", "Click a container to remove")

    def show_stats(self):
        total, occupied, free = count_stats(self.grid_data)
        messagebox.showinfo("Stats",
                            f"Total: {total}\nOccupied: {occupied}\nFree: {free}")

    #  Simulation
    def simulate(self):
        self.steps = 0
        self.max_steps = 20
        self.run_simulation()

    def run_simulation(self):
        if self.steps < self.max_steps:
            empty_cells = [(i, j) for i in range(ROWS) for j in range(COLS)
                           if self.grid_data[i][j] == ""]

            if not empty_cells:
                return

            i, j = random.choice(empty_cells)

            name = generate_container_name(i, j)
            self.grid_data[i][j] = name
            self.buttons[i][j].config(text=name, bg=OCCUPIED_COLOR)

            self.steps += 1
            self.update_dashboard()

            self.root.after(400, self.run_simulation)