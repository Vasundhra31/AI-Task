import threading

import cv2
import numpy as np

MAX_FRAME_BYTES = 2 * 1024 * 1024
MAX_FRAME_WIDTH = 1920
MAX_FRAME_HEIGHT = 1080


def decode_jpeg(data):
    if not data:
        raise ValueError("No camera frame was received.")
    if len(data) > MAX_FRAME_BYTES:
        raise ValueError("The camera frame is too large.")
    frame = cv2.imdecode(np.frombuffer(data, dtype=np.uint8), cv2.IMREAD_COLOR)
    if frame is None:
        raise ValueError("The camera frame is not a valid JPEG.")
    height, width = frame.shape[:2]
    if width > MAX_FRAME_WIDTH or height > MAX_FRAME_HEIGHT:
        raise ValueError("Camera frames must be no larger than 1920 × 1080.")
    return frame


class FrameMailbox:
    def __init__(self):
        self._condition = threading.Condition()
        self._frame = None
        self._sequence = 0
        self._closed = False

    def publish(self, frame):
        with self._condition:
            if self._closed:
                return False
            self._frame = frame
            self._sequence += 1
            self._condition.notify()
            return True

    def receive_after(self, sequence, timeout):
        with self._condition:
            self._condition.wait_for(lambda: self._sequence > sequence or self._closed, timeout)
            if self._sequence == sequence:
                return sequence, None
            return self._sequence, self._frame

    def close(self):
        with self._condition:
            self._closed = True
            self._condition.notify_all()
