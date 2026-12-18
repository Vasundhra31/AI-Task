
from pathlib import Path
import argparse

from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser(
        description="Vision Guard - Person Detection"
    )

    parser.add_argument(
        "--input",
        default="input/cctv.mp4",
        help="Path to input CCTV video"
    )

    parser.add_argument(
        "--confidence",
        type=float,
        default=0.35,
        help="Detection confidence threshold"
    )

    args = parser.parse_args()

    video_path = Path(args.input)

    if not video_path.is_file():
        raise SystemExit(f"Error: Video not found: {video_path}")

    if not 0.0 <= args.confidence <= 1.0:
        raise SystemExit("Error: Confidence must be between 0 and 1.")

    project_dir = Path(__file__).resolve().parent.parent
    output_dir = project_dir / "output"

    print("Loading YOLO model...")
    model = YOLO("yolo11n.pt")

    print(f"Processing video: {video_path}")

    results = model.predict(
        source=str(video_path),
        device="cpu",
        classes=[0],
        conf=args.confidence,
        stream=True,
        save=True,
        project=str(output_dir),
        name="person_detection",
        exist_ok=True
    )

    frame_count = 0

    for result in results:
        frame_count += 1

    print(f"Detection complete! Processed {frame_count} frames.")
    print(f"Processed video saved in: {output_dir / 'person_detection'}")


if __name__ == "__main__":
    main()
