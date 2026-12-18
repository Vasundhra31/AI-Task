# Vision Guard

A computer vision project that detects people in CCTV footage using Python and YOLO11n.

## Features
- CCTV video input
- Person detection
- Bounding boxes around detected people
- CPU-based inference
- Processed video output

## Technologies
- Python 3.12
- YOLO11n (Ultralytics)
- OpenCV
- PyTorch CPU

## Installation

Create virtual environment:

    python3.12 -m venv .venv
    source .venv/bin/activate

Install CPU-only PyTorch:

    pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu

Install dependencies:

    pip install -r requirements.txt

## Run

Place your video in the input folder.

    python src/detect.py

Use a different video:

    python src/detect.py --input input/your_video.mp4

Change confidence:

    python src/detect.py --confidence 0.50

## Output

Processed videos are saved in:

    output/person_detection/

## Current Status
- [x] Environment setup
- [x] YOLO11n integration
- [x] Person detection
- [x] Bounding box generation
- [x] Video output
- [x] Streaming inference

## Future Improvements
- Live CCTV support
- Multiple cameras
- Person counting
- Web monitoring dashboard
- Detection event logging
