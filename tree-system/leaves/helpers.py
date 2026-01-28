import json, os

WIDTH = 80
HEIGHT = 40

def empty_world():
    return {
        "grid": [[" " for _ in range(WIDTH)] for _ in range(HEIGHT)],
        "points": []
    }

def load_world(path):
    if not path or not os.path.exists(path):
        return empty_world()
    with open(path) as f:
        return json.load(f)

def save_world(world, path):
    with open(path, "w") as f:
        json.dump(world, f)
