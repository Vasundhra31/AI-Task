
# 🛡️ Vision Guard

An AI-powered CCTV person detection system built using Python, YOLO11n, OpenCV and Streamlit.

Vision Guard analyzes CCTV footage, detects people using artificial intelligence, draws bounding boxes around detected persons, and generates a processed video.

## Features

- Upload CCTV videos through a web dashboard.
- AI-powered person detection using YOLO11n.
- Bounding boxes around detected persons.
- Adjustable detection confidence.
- CPU-based video processing.
- Processed video preview directly on the dashboard.
- Download processed videos in MP4 format.
- Command-line video processing support.

## Technologies Used

- Python 3.12
- YOLO11n
- Ultralytics
- OpenCV
- PyTorch (CPU)
- Streamlit
- FFmpeg

## Project Structure

```text
Vision-Guard/
├── app.py
├── src/
│   └── detect.py
├── input/
├── output/
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository and enter the project directory.

Create a virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Install CPU-only PyTorch:

```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

Install project dependencies:

```bash
pip install -r requirements.txt
```

Install FFmpeg if it is not already available.

## Run the Web Dashboard

Start Vision Guard:

```bash
streamlit run app.py
```

Open the dashboard in your browser.

1. Upload a CCTV video.
2. Adjust the detection confidence.
3. Click Start Person Detection.
4. View the processed video with bounding boxes.
5. Download the processed video.

## Run Using Command Line

Place your CCTV video inside the input folder.

Run:

```bash
python src/detect.py
```

Use a different input video:

```bash
python src/detect.py --input input/your_video.mp4
```

Change detection confidence:

```bash
python src/detect.py --confidence 0.50
```

## Output

Processed videos are saved in:

```text
output/person_detection/
output/dashboard/
```

## Current Project Status

- [x] Environment setup
- [x] YOLO11n integration
- [x] Person detection
- [x] Bounding box generation
- [x] CCTV video processing
- [x] Streamlit web dashboard
- [x] Processed video playback
- [x] MP4 video download

## Future Improvements

- Live CCTV camera integration
- Multiple camera monitoring
- Person counting
- Detection event logging
- Real-time monitoring and alerts

## Author

Developed as a computer vision project using Python and AI.
