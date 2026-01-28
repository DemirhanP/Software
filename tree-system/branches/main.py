import os, random
from helpers import load_world, save_world, WIDTH, HEIGHT

SCENE = os.getenv("SCENE_PATH")
world = load_world(SCENE)

changed = False
new_points = []

for sx, sy in world["points"]:
    length = random.randint(4, 10)
    dx = random.choice([-1, 1])
    created = False
    cx = sx

    for _ in range(length):
        cx += dx
        if not (0 <= cx < WIDTH):
            break

        world["grid"][sy][cx] = "-"
        changed = True

        if random.random() < 0.25:
            new_points.append([cx, sy])
            created = True

    if not created:
        mid = sx + dx * (length // 2)
        if 0 <= mid < WIDTH:
            new_points.append([mid, sy])

if changed:
    world["points"] = new_points
    save_world(world, SCENE)
