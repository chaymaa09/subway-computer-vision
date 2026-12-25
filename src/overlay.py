"""Visual debugging information drawn over the webcam feed."""

from __future__ import annotations

import cv2
import numpy as np


def draw_status(
    frame: np.ndarray,
    pose_detected: bool,
    mirrored: bool,
    fps: float,
    started: bool,
    hands_joined_frames: int,
    armed: bool,
    detected_action: str,
    horizontal_position: str,
    lane_index: int,
    vertical_offset: float,
) -> None:
    """Draw the notebook-inspired start, lane, and vertical diagnostics."""
    status = "POSE DETECTED" if pose_detected else "STEP INTO FRAME"
    color = (64, 220, 64) if pose_detected else (30, 180, 255)
    start_text = "PLAYING" if started else f"JOIN HANDS TO START: {hands_joined_frames}/10"
    controller_text = "ARMED - KEYS ENABLED" if armed else "SAFE - KEYS DISABLED"
    controller_color = (50, 80, 255) if armed else (80, 210, 255)

    cv2.rectangle(frame, (12, 12), (520, 240), (20, 20, 20), thickness=-1)
    cv2.putText(frame, status, (25, 45), cv2.FONT_HERSHEY_SIMPLEX, 0.75, color, 2)
    cv2.putText(frame, f"FPS: {fps:.1f}", (25, 75), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (235, 235, 235), 1)
    preview = "MIRRORED" if mirrored else "NOT MIRRORED"
    cv2.putText(frame, f"State: {start_text}", (25, 102), cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 1)
    cv2.putText(frame, controller_text, (25, 129), cv2.FONT_HERSHEY_SIMPLEX, 0.55, controller_color, 1)
    cv2.putText(frame, f"Gesture: {detected_action}", (25, 156), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (235, 235, 235), 1)
    cv2.putText(frame, f"Zone: {horizontal_position}  Lane: {lane_index + 1}/3", (25, 174), cv2.FONT_HERSHEY_SIMPLEX, 0.50, (235, 235, 235), 1)
    cv2.putText(frame, f"Shoulder offset: {vertical_offset:+.0f}px (jump < -15, roll > +100)", (25, 193), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (180, 180, 180), 1)
    cv2.putText(frame, "R: reset  G: arm keys  M: mirror  Q: quit", (25, 212), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (235, 235, 235), 1)
    cv2.putText(frame, f"Preview: {preview}", (25, 229), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (180, 180, 180), 1)
