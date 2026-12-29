# Object Detection and Tracking System

![Python](https://img.shields.io/badge/Python-3.x-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-green)
![YOLO](https://img.shields.io/badge/YOLO11n-Detection-red)
![ByteTrack](https://img.shields.io/badge/ByteTrack-Tracking-orange)

## Project Overview
A real-time Object Detection and Tracking System developed using Python, OpenCV, YOLO11n and ByteTrack.

## Features
- Real-time Webcam Detection
- Video File Processing
- YOLO11n Object Detection
- ByteTrack Object Tracking
- Bounding Box Visualization
- Object Labels and Confidence Scores
- Unique Tracking IDs
- FPS Display
- Object Counting
- Processed Video Recording

## Technologies Used
- Python
- OpenCV
- YOLO11n
- ByteTrack
- NumPy

## Project Screenshot
![Object Detection](screenshots/object_detection.png)

## System Architecture
`mermaid
flowchart TD
 A[Video Input] --> B[OpenCV]
 B --> C[Frame Processing]
 C --> D[YOLO11n Detection]
 D --> E[ByteTrack Tracking]
 E --> F[Tracking IDs]
 F --> G[Display Results]
 G --> H[Save Output Video]
`",
",

`powershell
git clone https://github.com/vasuthevananushan75-code/Object-Detection-and-Tracking.git
cd Object-Detection-and-Tracking
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
`",
",

- GPU Acceleration
- DeepSORT Integration
- Advanced Object Analytics
- Graphical User Interface

## Author
Anushan

GitHub: https://github.com/vasuthevananushan75-code

---
⭐ Thank you for visiting my project!
