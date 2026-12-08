import pickle
import random

grid = [[1, 1, 1, 1, 1],
        [0, 0, 0, 0, 0],
        [1, 0, 1, 0, 1],
        [1, 0, 1, 0, 1],
        [1, 0, 0, 0, "X"],
        [1, 1, 1, 1, 1]]

qtable = {}

for i in range(len(grid)):
    for e in range(len(grid[0])):
        if grid[i][e] == 0:
            key = (i, e)
            qtable[key] = {"N": 0,
                           "E": 0,
                           "S": 0,
                           "W": 0}

current_pos = (1, 0)

reward = 0

episode = 0
steps = 0

def save_qtable(filename):
    global qtable
    pickle.dump(qtable, open(filename, 'wb'))

def read_qtable(filename):
    global qtable
    qtable = pickle.load(open(filename, 'rb'))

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
    if 0<=proposed_pos[0] < len(grid) and 0<=proposed_pos[1] < len(grid[0]):
        # Check whether the space is empty
        if grid[proposed_pos[0]][proposed_pos[1]] == 0:
            current_pos = proposed_pos
            steps += 1
            return -0.01
        elif grid[proposed_pos[0]][proposed_pos[1]] == "X":
            current_pos = proposed_pos
            episode += 1
            steps += 1
            steps = 0
            return +1
        else:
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
        move = max(qtable[current_pos], key = lambda k: qtable[current_pos][k])
    pos_snapshot = current_pos
    reward = player_move(move)
    if reward == 1:
        qtable[pos_snapshot][move] += learning_rate * (reward - qtable[pos_snapshot][move])
        current_pos = (1, 0)
    else:
        qtable[pos_snapshot][move] += learning_rate * (reward + discount_factor * max(qtable[current_pos].values()) - qtable[pos_snapshot][move])
