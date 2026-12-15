import random
import file_management
import config

current_pos = config.starting_pos

reward = 0

episode = 0
steps = 0

def player_move(direction):
    global current_pos
    global steps
    global episode
    match direction:
        case "N":
            proposed_pos = (current_pos[0]-1, current_pos[1])
        case "E":
            proposed_pos = (current_pos[0], current_pos[1]+1)
        case "S":
            proposed_pos = (current_pos[0]+1, current_pos[1])
        case "W":
            proposed_pos = (current_pos[0], current_pos[1]-1)
    # Check whether its in bounds
    if 0<=proposed_pos[0] < len(config.grid) and 0<=proposed_pos[1] < len(config.grid[0]):
        # Check whether the space is empty
        if config.grid[proposed_pos[0]][proposed_pos[1]] == 0:
            current_pos = proposed_pos
            steps += 1
            return -0.01
        elif config.grid[proposed_pos[0]][proposed_pos[1]] == "X":
            current_pos = proposed_pos
            episode += 1
            steps += 1
            steps = 0
            return +1
        else:
            steps += 1
            return -0.1
    else:
        return -0.1

def try_move(epsilon, learning_rate, discount_factor):
    global current_pos
    moves = ["N", "E", "S", "W"]

    random_number = random.random()

    if random_number < epsilon:
        move = random.choice(moves)
    else:
        move = max(file_management.qtable[current_pos], key = lambda k: file_management.qtable[current_pos][k])
    pos_snapshot = current_pos
    reward = player_move(move)
    if reward == 1:
        file_management.qtable[pos_snapshot][move] += learning_rate * (reward - file_management.qtable[pos_snapshot][move])
        reset_position()
    else:
        file_management.qtable[pos_snapshot][move] += learning_rate * (reward + discount_factor * max(file_management.qtable[current_pos].values()) - file_management.qtable[pos_snapshot][move])

def reset_position():
    global current_pos
    current_pos = config.starting_pos
