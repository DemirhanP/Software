import subprocess, json, os

SCENE = os.path.abspath("scene/world.json")
os.makedirs("scene", exist_ok=True)

SERVICES = {
    "1": "tree-trunk:v1",
    "2": "tree-branches:v1",
    "3": "tree-leaves:v1",
}

def reset():
    with open(SCENE, "w") as f:
        json.dump({
            "grid": [[" "]*80 for _ in range(40)],
            "points": []
        }, f)

def run(image):
    print(f"\n[running {image}]")
    subprocess.run([
        "docker", "run", "--rm",
        "-v", f"{os.getcwd()}/scene:/scene",
        "-e", "SCENE_PATH=/scene/world.json",
        image
    ])

def render():
    with open(SCENE) as f:
        w = json.load(f)
    print("\n--- WORLD ---")
    for r in w["grid"]:
        print("".join(r))
    print("-------------")

if not os.path.exists(SCENE):
    reset()

while True:
    print("\n1 trunk | 2 branches | 3 leaves | 9 render | 8 reset | 0 exit")
    c = input("> ").strip()
    if c == "0":
        break
    if c == "8":
        reset()
    elif c == "9":
        render()
    elif c in SERVICES:
        run(SERVICES[c])
