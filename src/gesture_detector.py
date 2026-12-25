"""Notebook-inspired gesture state machine for Subway Surfers."""

from __future__ import annotations

from enum import Enum
from math import hypot

from .pose_measurements import BodyMeasurement
from .config import (
    HANDS_JOINED_DISTANCE_PIXELS,
    IMAGE_CENTER_X,
    JUMP_VERTICAL_THRESHOLD_PIXELS,
    ROLL_VERTICAL_THRESHOLD_PIXELS,
    START_GESTURE_FRAMES,
)


class Action(str, Enum):
    NONE = "NONE"
    START = "START"
    LEFT = "LEFT"
    RIGHT = "RIGHT"
    JUMP = "JUMP"
    ROLL = "ROLL"


class GamePoseDetector:
    """Map pose landmarks to the notebook's start, lane, and vertical states."""

    def __init__(self) -> None:
        self.started = False
        self.hands_joined_frames = 0
        self.baseline_shoulder_y: float | None = None
        self.lane_index = 1
        self.vertical_index = 1
        self.horizontal_position = "CENTER"
        self.vertical_offset = 0.0

    def reset(self) -> None:
        self.__init__()

    def update(self, measurement: BodyMeasurement) -> Action:
        if not self.started:
            return self._check_start(measurement)

        self.horizontal_position = self._horizontal_position(
            measurement.shoulder_center_x, measurement.shoulder_width
        )
        self.vertical_offset = (
            measurement.shoulder_center_y - self.baseline_shoulder_y
        ) * measurement.frame_height
        action = self._vertical_action()
        return action if action is not Action.NONE else self._horizontal_action()

    def _check_start(self, measurement: BodyMeasurement) -> Action:
        self.hands_joined_frames = (
            self.hands_joined_frames + 1 if self._hands_joined(measurement) else 0
        )
        if self.hands_joined_frames < START_GESTURE_FRAMES:
            return Action.NONE

        self.started = True
        self.baseline_shoulder_y = measurement.shoulder_center_y
        self.lane_index = 1
        self.vertical_index = 1
        return Action.START

    def _vertical_action(self) -> Action:
        if (
            self.vertical_offset < -JUMP_VERTICAL_THRESHOLD_PIXELS
            and self.vertical_index == 1
        ):
            self.vertical_index = 2
            return Action.JUMP
        if (
            self.vertical_offset > ROLL_VERTICAL_THRESHOLD_PIXELS
            and self.vertical_index == 1
        ):
            self.vertical_index = 0
            return Action.ROLL
        if (
            -JUMP_VERTICAL_THRESHOLD_PIXELS
            <= self.vertical_offset
            <= ROLL_VERTICAL_THRESHOLD_PIXELS
        ):
            self.vertical_index = 1
        return Action.NONE

    def _horizontal_action(self) -> Action:
        if (
            self.horizontal_position == "LEFT" and self.lane_index != 0
        ) or (self.horizontal_position == "CENTER" and self.lane_index == 2):
            self.lane_index -= 1
            return Action.LEFT
        if (
            self.horizontal_position == "RIGHT" and self.lane_index != 2
        ) or (self.horizontal_position == "CENTER" and self.lane_index == 0):
            self.lane_index += 1
            return Action.RIGHT
        return Action.NONE

    @staticmethod
    def _hands_joined(measurement: BodyMeasurement) -> bool:
        if None in (
            measurement.left_wrist_x,
            measurement.left_wrist_y,
            measurement.right_wrist_x,
            measurement.right_wrist_y,
        ):
            return False
        wrist_distance = hypot(
            (measurement.left_wrist_x - measurement.right_wrist_x)
            * measurement.frame_width,
            (measurement.left_wrist_y - measurement.right_wrist_y)
            * measurement.frame_height,
        )
        return wrist_distance <= HANDS_JOINED_DISTANCE_PIXELS

    @staticmethod
    def _horizontal_position(
        shoulder_center_x: float, shoulder_width: float | None = None
    ) -> str:
        if shoulder_width is None:
            shoulder_width = 0.0
        left_shoulder_x = shoulder_center_x - shoulder_width / 2
        right_shoulder_x = shoulder_center_x + shoulder_width / 2
        if right_shoulder_x <= IMAGE_CENTER_X:
            return "LEFT"
        if left_shoulder_x >= IMAGE_CENTER_X:
            return "RIGHT"
        return "CENTER"
