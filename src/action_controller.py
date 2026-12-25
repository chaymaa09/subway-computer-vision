"""Safe, explicit keyboard output for the browser game."""

from __future__ import annotations

import time

import pyautogui

from .config import ACTION_COOLDOWN_SECONDS
from .gesture_detector import Action


class ActionController:
    """Emit arrow keys only while armed by the user."""

    def __init__(self, cooldown_seconds: float = ACTION_COOLDOWN_SECONDS) -> None:
        self.armed = False
        self.cooldown_seconds = cooldown_seconds
        self._last_action_time = 0.0
        self.last_sent = Action.NONE

    def toggle_armed(self) -> bool:
        self.armed = not self.armed
        self.last_sent = Action.NONE
        return self.armed

    def arm(self) -> None:
        """Enable key output after the in-camera start gesture."""
        self.armed = True
        self.last_sent = Action.NONE

    def send(self, action: Action) -> bool:
        """Send a mapped arrow key. Returns whether a key was actually emitted."""
        if not self.armed or action in (Action.NONE, Action.START):
            return False
        now = time.monotonic()
        if now - self._last_action_time < self.cooldown_seconds:
            return False

        key_map = {
            Action.LEFT: "left",
            Action.RIGHT: "right",
            Action.JUMP: "up",
            Action.ROLL: "down",
        }
        pyautogui.press(key_map[action])
        self._last_action_time = now
        self.last_sent = action
        return True
