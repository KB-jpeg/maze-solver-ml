from gui import draw_grid, root, epsilon, delay, pause, learning_rate, discount_factor
import agent

def update():
    if not pause.get():
        agent.try_move(epsilon.get(), learning_rate.get(), discount_factor.get())
        draw_grid(agent.grid, agent.current_pos)

    root.after(delay.get(), update)

draw_grid(agent.grid, agent.current_pos)
update()
root.mainloop()
