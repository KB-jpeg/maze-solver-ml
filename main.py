from gui import draw_grid, root, epsilon, delay, pause, learning_rate, discount_factor
import agent
import config
import file_management

file_management.reset_qtable()

def update():
    file_management.validate_qtable(file_management.qtable, config.grid)
    if not pause.get():
        agent.try_move(epsilon.get(), learning_rate.get(), discount_factor.get())
        draw_grid(config.grid, agent.current_pos)

    root.after(delay.get(), update)

draw_grid(config.grid, agent.current_pos)
update()
root.mainloop()
