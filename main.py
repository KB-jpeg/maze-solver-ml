from gui import draw_grid, root, epsilon, delay, pause, learning_rate, discount_factor
import agent
import config
import file_management
import gui

file_management.reset_qtable()

def reset_timer_and_pos():
    global timer
    agent.reset_position()
    root.after_cancel(timer)
    timer = root.after(delay.get(), update)
    draw_grid(config.grid, agent.current_pos)
    agent.steps = 0

gui.button_reset_position.config(command=reset_timer_and_pos)

def update():
    global timer
    if not pause.get():
        agent.try_move(epsilon.get(), learning_rate.get(), discount_factor.get())
        draw_grid(config.grid, agent.current_pos)

    timer = root.after(delay.get(), update)

draw_grid(config.grid, agent.current_pos)
update()
root.mainloop()
