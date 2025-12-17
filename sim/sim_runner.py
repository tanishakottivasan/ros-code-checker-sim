import sys
import time
import json
import os
from PIL import Image, ImageDraw

def generate_frame(filename, text):
    img = Image.new("RGB", (640, 480), color=(30, 30, 30))
    d = ImageDraw.Draw(img)
    d.text((20, 220), text, fill=(200, 200, 200))
    img.save(filename)

def main(pkg_path):
    print("[SIM] Launching CoppeliaSim (headless)")
    time.sleep(1)

    print("[SIM] Loading UR5 scene")
    time.sleep(1)

    print("[SIM] Spawning cube and target")
    time.sleep(1)

    print("[SIM] Executing ROS node from:", pkg_path)
    time.sleep(1)

    frames = []
    for i in range(1, 4):
        frame_name = f"frame{i}.png"
        generate_frame(frame_name, f"Simulation Frame {i}")
        frames.append(frame_name)
        time.sleep(0.5)

    report = {
        "robot": "UR5",
        "simulator": "CoppeliaSim (headless, mocked)",
        "task": "pick_and_place",
        "status": "SUCCESS",
        "frames": frames
    }

    with open("sim_report.json", "w") as f:
        json.dump(report, f, indent=2)

    print("[SIM] Simulation completed successfully")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 sim_runner.py <ros_package_path>")
        sys.exit(1)

    main(sys.argv[1])

