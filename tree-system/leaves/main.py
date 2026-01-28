import os, random, math
from helpers import load_world, save_world, WIDTH, HEIGHT

SCENE = os.getenv("SCENE_PATH")
world = load_world(SCENE)

changed = False

if not world["points"]:
    world["points"].append([WIDTH // 2, HEIGHT // 2])

for cx, cy in world["points"]:
    radius = random.randint(2, 4)

    for _ in range(16):
        a = random.uniform(0, 2 * math.pi)
        r = random.uniform(0, radius)
        x = int(cx + r * math.cos(a))
        y = int(cy + r * math.sin(a))

        if 0 <= x < WIDTH and 0 <= y < HEIGHT:
            world["grid"][y][x] = "o"
            changed = True

if changed:
    save_world(world, SCENE)
