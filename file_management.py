import json
import config
import copy

qtable = {}

def reset_qtable():
    global qtable
    qtable = {}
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
    try:
        with open(filename, "r") as f:
            data = json.load(f)
        new = {}
        for key in data:
            a, b = key.split(", ")
            if (int(a), int(b)) in qtable:
                new[(int(a), int(b))] = data[key]
        
        reset_qtable()
        qtable.update(new)
    except Exception as e:
        print(f"Error loading Q table: {e}")

