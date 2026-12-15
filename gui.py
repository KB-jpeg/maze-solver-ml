import tkinter as tk
from tkinter import *
from tkinter.filedialog import asksaveasfilename, askopenfilename
import agent
import file_management
import config

root = tk.Tk()
parent_frame = tk.Frame()
parent_frame.pack(expand=True)

cell_size = 150
width = cell_size * len(config.grid[0])
height = cell_size * len(config.grid)

canvas = tk.Canvas(parent_frame, width=width, height=height, bd = 0, highlightthickness = 0, bg="white")
canvas.pack(side="left")
cell = canvas.create_rectangle

frame = tk.Frame(parent_frame)
frame.pack(side="left", padx=20, pady=20)
frame.columnconfigure(0, weight=1, minsize=175)
frame.columnconfigure(1, weight=1, minsize=175)
frame.rowconfigure(0, weight=1, minsize=75)
frame.rowconfigure(1, weight=1, minsize=75)
frame.rowconfigure(2, weight=1, minsize=75)
frame.rowconfigure(3, weight=1, minsize=75)
frame.rowconfigure(4, weight=1, minsize=75)

epsilon = DoubleVar(value=0.2)
delay = IntVar(value=500)
discount_factor = DoubleVar(value=0.95)
learning_rate = DoubleVar(value=0.1)
pause = BooleanVar(value=True)

label_steps = tk.Label(frame, text=f"Steps: {agent.steps}")
label_steps.grid(row=0, column=0)

label_episode = tk.Label(frame, text=f"Episode: {agent.episode}")
label_episode.grid(row=0, column=1)

slider_epsilon = tk.Scale(frame, variable=epsilon, from_=0, to=1, resolution=0.01, orient=HORIZONTAL, label="Epsilon")
slider_epsilon.grid(row=1, column=0)

slider_delay = tk.Scale(frame, variable=delay, from_=1, to=1000, resolution=1, orient=HORIZONTAL, label="Delay")
slider_delay.grid(row=1, column=1)

slider_discount_factor = tk.Scale(frame, variable=discount_factor, from_=0, to=1, resolution=0.01, orient=HORIZONTAL, label="Discount factor")
slider_discount_factor.grid(row=2, column=0)

slider_learning_rate = tk.Scale(frame, variable=learning_rate, from_=0, to=1, resolution=0.01, orient=HORIZONTAL, label="Learning rate")
slider_learning_rate.grid(row=2, column=1)

def toggle_pause():
    pause.set(not pause.get())

button_pause = tk.Button(frame, text="Play/Pause", command=toggle_pause)
button_pause.grid(row=3, column=0, columnspan=2, sticky="ew", pady=10)

button_reset_qtable = tk.Button(frame, text="Reset Q table", command=file_management.reset_qtable)
button_reset_qtable.grid(row=5, column=0, sticky="ew", pady=5)

button_reset_position = tk.Button(frame, text="Reset position")
button_reset_position.grid(row=5, column=1, stick="ew", pady=5)

def save_file():
    file = asksaveasfilename(defaultextension=".json", filetypes=(("JSON file", "*.json"),("All Files", "*.*")))
    if file:
        file_management.save_qtable(file)

def open_file():
    file = askopenfilename(defaultextension=".json", filetypes=(("JSON file", "*.json"),("All Files", "*.*")))
    if file:
        file_management.read_qtable(file)

btn_save = tk.Button(frame, text = 'Save', command = lambda : save_file())
btn_save.grid(row=4, column=0, sticky="ew", pady=10)

btn_load = tk.Button(frame, text = 'Load', command = lambda : open_file())
btn_load.grid(row=4, column=1, sticky="ew", pady=10)

def draw_grid(grid, current_pos):
    canvas.delete("all")
    for i in range(len(grid)):
        for e in range(len(grid[i])):
            if grid[i][e] == 1:
                color = config.wall_color
            elif grid[i][e] == 0:
                color = "white"
            elif grid[i][e] == "X":
                color = config.target_color
            x = e*cell_size
            y = i*cell_size
            cell((x, y, x+cell_size, y+cell_size), fill=color, outline="")
    x = current_pos[1]*cell_size
    y = current_pos[0]*cell_size
    cell((x, y, x+cell_size, y+cell_size), fill=config.player_color, outline="")
    label_steps.config(text=f"Steps: {agent.steps}")
    label_episode.config(text=f"Episode: {agent.episode}")
