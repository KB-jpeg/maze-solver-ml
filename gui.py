import tkinter as tk
from tkinter import *
from tkinter.filedialog import asksaveasfilename, askopenfilename
import agent

root = tk.Tk()

WIDTH = 750
HEIGHT = 750

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bd = 0, highlightthickness = 0, bg="white")
canvas.pack()
cell = canvas.create_rectangle

epsilon = DoubleVar(value=0.2)
delay = IntVar(value=500)
discount_factor = DoubleVar(value=0.95)
learning_rate = DoubleVar(value=0.1)
pause = BooleanVar(value=True)


label_steps = tk.Label(root, text=f"Steps: {agent.steps}")
label_steps.pack()

label_episode = tk.Label(root, text=f"Episode: {agent.episode}")
label_episode.pack()


slider_epsilon = tk.Scale(root, variable=epsilon, from_=0, to=1, resolution=0.01, orient=HORIZONTAL, label="Epsilon")
slider_epsilon.pack()

slider_delay = tk.Scale(root, variable=delay, from_=1, to=1000, resolution=1, orient=HORIZONTAL, label="Delay")
slider_delay.pack()

slider_discount_factor = tk.Scale(root, variable=discount_factor, from_=0, to=1, resolution=0.01, orient=HORIZONTAL, label="Discount factor")
slider_discount_factor.pack()

slider_learning_rate = tk.Scale(root, variable=learning_rate, from_=0, to=1, resolution=0.01, orient=HORIZONTAL, label="Learning rate")
slider_learning_rate.pack()

def toggle_pause():
    pause.set(not pause.get())

button_pause = tk.Button(root, text="Play/Pause", command=toggle_pause)
button_pause.pack()

def save_file():
    file = asksaveasfilename()
    if file:
        agent.save_qtable(file)

def open_file():
    file = askopenfilename()
    if file:
        agent.read_qtable(file)

btn = tk.Button(root, text = 'Save', command = lambda : save_file())
btn.pack()

btn = tk.Button(root, text = 'Load', command = lambda : open_file())
btn.pack()

def draw_grid(grid, current_pos):
    canvas.delete("all")
    for i in range(len(grid)):
        for e in range(len(grid[i])):
            if grid[i][e] == 1:
                color = "#000000"
            elif grid[i][e] == 0:
                color = "white"
            elif grid[i][e] == "X":
                color = "yellow"
            x = e*150
            y = i*150
            cell((x, y, x+150, y+150), fill=color, outline="")
    x = current_pos[1]*150
    y = current_pos[0]*150
    cell((x, y, x+150, y+150), fill="green", outline="")
    label_steps.config(text=f"Steps: {agent.steps}")
    label_episode.config(text=f"Episode: {agent.episode}")
