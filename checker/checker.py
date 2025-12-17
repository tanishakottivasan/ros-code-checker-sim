import os
import json
import subprocess
import sys

def check_package(path):
    path = os.path.abspath(path)

    report = {
        "syntax": [],
        "structure": [],
        "ros_usage": [],
        "status": "PASS"
    }

    # Must be a ROS package root
    if not os.path.isfile(os.path.join(path, "package.xml")):
        report["structure"].append("Not a ROS package root (missing package.xml)")
        report["status"] = "FAIL"
        return report

    if not os.path.isfile(os.path.join(path, "setup.py")):
        report["structure"].append("Missing setup.py")

    # Walk files
    for root, _, files in os.walk(path):

        # Do NOT scan nested ROS packages
        if root != path and os.path.isfile(os.path.join(root, "package.xml")):
            continue

        for f in files:
            if not f.endswith(".py"):
                continue

            file_path = os.path.join(root, f)

            # Ignore junk files
            if f in ["setup.py", "__init__.py"]:
                continue
            if "/test/" in file_path:
                continue

            # ---------- Syntax check ----------
            result = subprocess.run(
                ["python3", "-m", "py_compile", file_path],
                capture_output=True,
                text=True
            )
            if result.returncode != 0:
                report["syntax"].append(f"Syntax error in {file_path}")

            # ---------- ROS usage check ----------
            try:
                with open(file_path, "r") as src:
                    code = src.read()

                    if "rclpy.init" not in code:
                        report["ros_usage"].append(f"{f}: missing rclpy.init()")

                    if (
                        "create_publisher" not in code
                        and "create_subscription" not in code
                    ):
                        report["ros_usage"].append(f"{f}: no pub/sub detected")

            except Exception as e:
                report["syntax"].append(f"Cannot read {file_path}: {e}")

    if report["syntax"] or report["structure"] or report["ros_usage"]:
        report["status"] = "FAIL"

    return report


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 checker.py <ros_package_path>")
        sys.exit(1)

    pkg_path = sys.argv[1]
    result = check_package(pkg_path)

    with open("report.json", "w") as jf:
        json.dump(result, jf, indent=4)

    with open("report.txt", "w") as tf:
        for k, v in result.items():
            tf.write(f"{k}: {v}\n")

    print("Check complete. Reports generated.")
