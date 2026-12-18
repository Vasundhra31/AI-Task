
import subprocess
import streamlit as st
from pathlib import Path
from ultralytics import YOLO
import tempfile

PROJECT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_DIR / "output" / "dashboard"

st.set_page_config(
    page_title="Vision Guard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Vision Guard")
st.subheader("AI-Powered CCTV Person Detection")

st.write("Upload CCTV footage and let AI detect people automatically.")

uploaded_file = st.file_uploader(
    "Upload CCTV Video",
    type=["mp4", "avi", "mov"]
)

confidence = st.slider(
    "Detection Confidence",
    min_value=0.1,
    max_value=0.9,
    value=0.35,
    step=0.05
)

if uploaded_file is not None:
    st.video(uploaded_file)

    if st.button("Start Person Detection"):
        input_path = None

        with st.spinner("AI is processing your video..."):
            try:
                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=Path(uploaded_file.name).suffix
                ) as temp:
                    temp.write(uploaded_file.getbuffer())
                    input_path = Path(temp.name)

                model = YOLO(str(PROJECT_DIR / "yolo11n.pt"))

                results = model.predict(
                    source=str(input_path),
                    device="cpu",
                    classes=[0],
                    conf=confidence,
                    stream=True,
                    save=True,
                    project=str(PROJECT_DIR / "output"),
                    name="dashboard",
                    exist_ok=True
                )

                frame_count = 0
                person_count = 0

                for result in results:
                    frame_count += 1
                    person_count += len(result.boxes)

                output_path = (
                    OUTPUT_DIR / f"{input_path.stem}.avi"
                )

                st.success("Person detection completed!")

                col1, col2 = st.columns(2)
                col1.metric("Frames Processed", frame_count)
                col2.metric("Total Person Detections", person_count)

                if output_path.exists():
                    mp4_path = output_path.with_suffix(".mp4")

                    subprocess.run(
                        [
                            "ffmpeg",
                            "-y",
                            "-i", str(output_path),
                            "-vcodec", "libx264",
                            "-pix_fmt", "yuv420p",
                            "-movflags", "+faststart",
                            str(mp4_path)
                        ],
                        check=True,
                        capture_output=True
                    )

                    st.subheader("Processed CCTV Video")
                    st.video(str(mp4_path))

                    with open(mp4_path, "rb") as video:
                        st.download_button(
                            "Download Processed Video",
                            video,
                            file_name="vision_guard_output.mp4",
                            mime="video/mp4"
                        )
                else:
                    st.error("Processed video file was not found.")

            except Exception as error:
                st.error(f"Detection failed: {error}")

            finally:
                if input_path is not None:
                    input_path.unlink(missing_ok=True)

else:
    st.info("Upload a CCTV video to begin detection.")

st.divider()
st.caption("Vision Guard | Python • YOLO11n • OpenCV")
