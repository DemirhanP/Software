import os, random
from helpers import load_world, save_world, WIDTH, HEIGHT

SCENE = os.getenv("SCENE_PATH")
world = load_world(SCENE)

changed = False
new_points = []

# ensure starting spawn
if not world["points"]:
    world["points"].append([WIDTH // 2, HEIGHT - 1])

for sx, sy in world["points"]:
    height = random.randint(6, 15)
    created = False

    for i in range(height):
        y = sy - i
        if y < 0:
            break

        world["grid"][y][sx] = "|"
        changed = True

        if random.random() < 0.3:
            nx = sx + random.choice([-1, 1])
            if 0 <= nx < WIDTH:
                new_points.append([nx, y])
                created = True

    if not created:
        new_points.append([sx, max(0, sy - height // 2)])

world["points"] = new_points

if changed:
    save_world(world, SCENE)
