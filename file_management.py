import json
import config
import copy

qtable = {}

def reset_qtable():
    for i in range(len(config.grid)):
        for e in range(len(config.grid[0])):
            if config.grid[i][e] == 0:
                key = (i, e)
                qtable[key] = {"N": 0,
                            "E": 0,
                            "S": 0,
                            "W": 0}

def save_qtable(filename):
    qtable_copy = {}
    for key in qtable.keys():
        a, b = str(key)[1:-1].split(", ")
        qtable_copy[f"{a}, {b}"] = qtable[key]
    data = json.dumps(qtable_copy)
    with open(filename, "w") as f:
        f.write(data)

def read_qtable(filename):
    with open(filename, "r") as f:
        data = json.load(f)
    for key in data:
        a, b = key.split(", ")
        qtable[(int(a), int(b))] = data[key]

def validate_qtable(qtable, grid):
    for i in range(len(grid)):
        for e in range(len(grid[0])):
            if grid[i][e] == 0:
                print(f"Grid number: ({i}, {e})")
                print(f"qtable.keys(): {qtable.keys()}")
                if (i, e) not in qtable.keys():
                    print(f"({i}, {e}) is not in qtable.keys(){10*"!"}")
    for key in qtable.keys():
        if grid[key[0]][key[1]] not in (0, "X"):
            print(f"({key[0]}, {key[1]}) is in qtable.keys() but not in the grid")



