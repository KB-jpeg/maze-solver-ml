from gui import draw_grid, root, epsilon, delay, pause
import agent

def update():
    if not pause.get():
        agent.try_move(epsilon.get())
        draw_grid(agent.grid, agent.current_pos)

    root.after(delay.get(), update)

draw_grid(agent.grid, agent.current_pos)
update()
root.mainloop()


