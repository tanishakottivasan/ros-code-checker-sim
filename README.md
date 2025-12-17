# ROS Code Checker and Simulation Preview Tool

## Overview
This project implements a lightweight ROS2 code validation and simulation preview system for robotic arm applications. It validates ROS packages, performs static safety checks, and executes a headless simulation workflow through a minimal web interface.

The system is designed to demonstrate end-to-end ROS development practices including code validation, simulation orchestration, logging, and experiment documentation.

---

## Features
- Accepts ROS2 Python packages
- Syntax validation and ROS structure checks
- Detection of ROS node usage (publishers, subscribers, initialization)
- Text and JSON validation reports
- Headless simulation workflow for a 6-DOF robotic arm (UR5)
- Simulation preview frames and structured result report
- Minimal Flask-based web interface

---

## Project Structure
ros-code-checker-sim/
├── checker/
│ ├── checker.py
│ ├── report.json
│ └── report.txt
├── sim/
│ ├── sim_runner.py
│ ├── sim_report.json
│ └── frame1.png, frame2.png, frame3.png
├── web/
│ └── app.py
├── test_packages/
│ ├── good_pick_place/
│ └── bad_pick_place/
└── README.md


---

## Requirements
- Ubuntu 22.04 (WSL2 supported)
- Python 3.8+
- ROS 2 Humble
- Flask
- Pillow (for simulation frame generation)

---

## Setup Instructions

### 1. Clone Repository
```bash
git clone <your-github-repo-url>
cd ros-code-checker-sim

###2. Install Dependencies
pip3 install flask pillow

###Ensure ROS2 Humble is sourced:
source /opt/ros/humble/setup.bash


#Running the Code Checker
##Validate a Correct Package
cd checker
python3 checker.py ../test_packages/good_pick_place

##Validate a Faulty Package
python3 checker.py ../test_packages/bad_pick_place


##Validation reports are generated as:

report.txt

report.json

#Running the Web Interface

##Start the Flask server:

cd web
python3 app.py


##Server runs at:

http://127.0.0.1:5000

API Endpoints
Code Validation
POST /check


#Example:

curl -X POST http://127.0.0.1:5000/check \
-H "Content-Type: application/json" \
-d '{"path":"../test_packages/good_pick_place"}'

#Run Simulatio
POST /run_sim


#Example:

curl -X POST http://127.0.0.1:5000/run_sim \
-H "Content-Type: application/json" \
-d '{"path":"../test_packages/good_pick_place"}'

#Simulation Details

A headless simulation abstraction is used to represent robotic arm execution.

The workflow simulates loading a UR5 robot, executing a pick-and-place task, and capturing results.

#Output artifacts:

sim_report.json

Simulation preview frames (frame1.png, frame2.png, frame3.png)

This design allows future integration with full simulators such as Gazebo or CoppeliaSim without changing system interfaces.

#Test Packages

good_pick_place: Valid ROS2 package that passes all checks

bad_pick_place: Faulty ROS2 package designed to fail validation

#Demo

A short demo video (1–2 minutes) demonstrates:

Code validation

Simulation execution

Preview artifact generation
