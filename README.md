# Autonomous Robotic Bronchoscopy Simulation

## Overview
This repository contains a closed-loop ROS 2 and Gazebo simulation of a flexible robotic bronchoscope navigating a simulated bronchial tree. The system relies on visual feedback processing to autonomously articulate the distal tip, successfully avoiding tissue collision during insertion.

Developed by the Biomedical Engineering team (SBME 27) at Cairo University: Andrew, Fekry, Hagras, Fady, and Zee.

## Clinical Rationale & Engineering Depth
Navigating the human respiratory tract requires immense precision; accidental collisions with the mucosal walls can cause severe patient trauma and bleeding. This simulation solves this by replacing manual steering with a vision-based PID feedback loop.

### Core System Components:
* **Distal Sensor Technology:** A simulated CMOS camera captures the internal environment at 30 FPS.
* **Cold LED Illumination:** A custom fiber-optic spotlight illuminates the pitch-black airway without washing out the visual feed, allowing the algorithm to identify the dark lumen (the open airway).
* **Electromechanical Actuation:** The flexible tip is modeled as a high-friction revolute joint in URDF, mimicking the pull-wire mechanisms of a real endoscope.
* **Closed-Loop MATLAB Controller:** A dedicated node that receives the CMOS feed, applies a Gaussian blur to filter out wall textures, identifies the deepest dark pixel, and calculates a dynamic PID response to actuate the bending tip smoothly around curves.

## Technical Architecture
* **Environment:** Ubuntu (WSL2)
* **Simulation:** Gazebo Harmonic & ROS 2 Humble
* **Control Node:** MATLAB (Computer Vision Toolbox, ROS 2 Toolbox)
* **Anatomy:** Custom SDF world featuring faceted miter-joint geometry to simulate smooth anatomical curves.
