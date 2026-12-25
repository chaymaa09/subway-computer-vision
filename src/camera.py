"""Webcam lifecycle and frame-rate utilities."""

from __future__ import annotations

import time

import cv2
import numpy as np


class Camera:
    """A small, explicit wrapper around the default webcam."""

    def __init__(self, device_index: int = 0, width: int = 1280, height: int = 720) -> None:
        self._capture = cv2.VideoCapture(device_index, cv2.CAP_DSHOW)
        if not self._capture.isOpened():
            self._capture = cv2.VideoCapture(device_index)
        if not self._capture.isOpened():
            raise RuntimeError(
                "Could not open webcam. Check that it is connected and not in use by another app."
            )

        self._capture.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self._capture.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
        self._previous_time = time.perf_counter()
        self.fps = 0.0

    def read(self) -> np.ndarray:
        """Return the next BGR frame and update the rolling FPS estimate."""
        ok, frame = self._capture.read()
        if not ok or frame is None:
            raise RuntimeError("Could not read a frame from the webcam.")

        now = time.perf_counter()
        elapsed = now - self._previous_time
        self._previous_time = now
        if elapsed > 0:
            instantaneous_fps = 1 / elapsed
            self.fps = instantaneous_fps if self.fps == 0 else 0.9 * self.fps + 0.1 * instantaneous_fps
        return frame

    @staticmethod
    def mirror(frame: np.ndarray) -> np.ndarray:
        return cv2.flip(frame, 1)

    @staticmethod
    def show(window_name: str, frame: np.ndarray) -> None:
        cv2.imshow(window_name, frame)

    @staticmethod
    def wait_key(delay_ms: int) -> int:
        return cv2.waitKey(delay_ms) & 0xFF

    def close(self) -> None:
        self._capture.release()
        cv2.destroyAllWindows()
