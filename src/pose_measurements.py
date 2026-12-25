"""Body measurements extracted from MediaPipe Pose landmarks."""

from __future__ import annotations

from dataclasses import dataclass

from .config import MIN_LANDMARK_VISIBILITY


@dataclass(frozen=True)
class BodyMeasurement:
    """Scale-independent horizontal pose measurements for one video frame."""

    shoulder_center_x: float
    shoulder_center_y: float
    shoulder_width: float
    hip_center_y: float
    left_wrist_x: float | None
    left_wrist_y: float | None
    right_wrist_x: float | None
    right_wrist_y: float | None
    frame_width: int = 1280
    frame_height: int = 720


def measurement_from_landmarks(
    landmarks, frame_width: int = 1280, frame_height: int = 720
) -> BodyMeasurement | None:
    """Extract shoulder center and scale from MediaPipe normalized landmarks."""
    left_shoulder, right_shoulder = landmarks[11], landmarks[12]
    left_hip, right_hip = landmarks[23], landmarks[24]
    if min(
        left_shoulder.visibility,
        right_shoulder.visibility,
        left_hip.visibility,
        right_hip.visibility,
    ) < MIN_LANDMARK_VISIBILITY:
        return None

    shoulder_width = abs(right_shoulder.x - left_shoulder.x)
    if shoulder_width < 0.03:
        return None
    left_wrist, right_wrist = landmarks[15], landmarks[16]
    wrists_visible = (
        min(left_wrist.visibility, right_wrist.visibility)
        >= MIN_LANDMARK_VISIBILITY
    )
    return BodyMeasurement(
        shoulder_center_x=(left_shoulder.x + right_shoulder.x) / 2,
        shoulder_center_y=(left_shoulder.y + right_shoulder.y) / 2,
        shoulder_width=shoulder_width,
        hip_center_y=(left_hip.y + right_hip.y) / 2,
        left_wrist_x=left_wrist.x if wrists_visible else None,
        left_wrist_y=left_wrist.y if wrists_visible else None,
        right_wrist_x=right_wrist.x if wrists_visible else None,
        right_wrist_y=right_wrist.y if wrists_visible else None,
        frame_width=frame_width,
        frame_height=frame_height,
    )
