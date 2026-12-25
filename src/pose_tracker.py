"""MediaPipe Pose landmark detection."""

from __future__ import annotations

import cv2
import mediapipe as mp
import numpy as np


class PoseTracker:
    """Detect and render one person's body pose in webcam frames."""

    def __init__(self) -> None:
        self._mp_pose = mp.solutions.pose
        self._drawing = mp.solutions.drawing_utils
        self._drawing_styles = mp.solutions.drawing_styles
        self._pose = self._mp_pose.Pose(
            static_image_mode=False,
            model_complexity=1,
            enable_segmentation=False,
            min_detection_confidence=0.6,
            min_tracking_confidence=0.6,
        )

    def process(self, frame: np.ndarray):
        """Run Pose on a BGR OpenCV frame."""
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        rgb_frame.flags.writeable = False
        result = self._pose.process(rgb_frame)
        rgb_frame.flags.writeable = True
        return result

    def draw_landmarks(self, frame: np.ndarray, result) -> np.ndarray:
        """Draw the detected skeleton on a copy of ``frame``."""
        output = frame.copy()
        if result.pose_landmarks:
            self._drawing.draw_landmarks(
                output,
                result.pose_landmarks,
                self._mp_pose.POSE_CONNECTIONS,
                landmark_drawing_spec=self._drawing_styles.get_default_pose_landmarks_style(),
            )
        return output

    def close(self) -> None:
        self._pose.close()
