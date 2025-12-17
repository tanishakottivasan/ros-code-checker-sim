import os
import json
import subprocess
import sys

def check_package(path):
    report = {
        "structure": [],
        "ros_usage": [],
        "status": "PASS"
    }

    # 1. Structure checks
    if not os.path.exists(os.path.join(path, "package.xml")):
        report["structure"].append("Missing package.xml")

    if not os.path.exists(os.path.join(path, "setup.py")):
        report["structure"].append("Missing setup.py")

    # 2. Python syntax check
    for root, _, files in os.walk(path):
        for f in files:
            if f.endswith(".py"):
                file_path = os.path.join(root, f)
                    ["python3", "-m", "py_compile", file_path],
                    capture_output=True,
                    text=True
                )
                if result.returncode != 0:
                    report["syntax"].append(f"Syntax error in {f}")

                # 3. ROS API usage check
                with open(file_path, "r") as code:
                    content = code.read()
                    if "rclpy.init" not in content:
                        report["ros_usage"].append(f"{f}: no pub/sub detected")

    if report["syntax"] or report["structure"]:
        report["status"] = "FAIL"

    return report


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 checker.py <ros_package_path>")
        sys.exit(1)

    pkg_path = sys.argv[1]
    result = check_package(pkg_path)

    with open("report.json", "w") as f:
        json.dump(result, f, indent=4)

    with open("report.txt", "w") as f:
        for k, v in result.items():
            f.write(f"{k}: {v}\n")

    print("Check complete. Reports generated.")
