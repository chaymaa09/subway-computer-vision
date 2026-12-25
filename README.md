# Gesture-Controlled Subway Surfers

A real-time computer-vision controller for the browser version of Subway
Surfers. A webcam feed is processed with MediaPipe Pose; recognized gestures
are converted into game keyboard commands.

## Current milestone

The current milestone opens the webcam, calibrates a neutral pose, recognizes
lane shifts, physical jumps, and a discreet roll gesture, then sends matching
arrow keys to the focused game.

## Prerequisite

Create a virtual environment with your installed Python version first. If
MediaPipe cannot be installed for that version, install Python **3.12 (64-bit)**
and repeat the setup using `py -3.12`. Python 3.12 is the recommended fallback
for this project on Windows.

## Setup (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell prevents activation, run this once for the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
```

Fallback command after installing Python 3.12:

```powershell
py -3.12 -m venv .venv
```

## Run

```powershell
python main.py
```

Controls in the camera window:

- `Q` or `Esc`: quit
- `M`: toggle the mirrored preview
- `R`: reset the detector and neutral-pose baseline
- `G`: arm/disarm browser keyboard output after calibration

## Test with Poki

1. Run `python main.py`, stand naturally facing the camera, and join both hands
   for ten consecutive frames to establish the neutral shoulder line.
2. Test each movement in the preview: move both shoulders left/right of the
   image midpoint, jump so your shoulders rise by more than 15 pixels, and
   crouch so they drop by more than 100 pixels. The overlay should report each
   gesture once.
3. Open the [Poki game](https://poki.com/en/g/subway-surfers), start its run,
   and click the game so its browser tab has keyboard focus.
4. Return focus to the preview just long enough to press `G`, then click the
   game again. The overlay reports `ARMED - KEYS ENABLED`.
5. Shift left or right and return to neutral after each lane change.

The controller deliberately sends one key per gesture. Return to a neutral
standing pose after every lane shift, jump, or roll before triggering the next
action. Press `G` again to immediately disable key output.

## Gesture mapping

| Physical movement | Browser key | Game action |
| --- | --- | --- |
| Shift torso left/right | Left/Right | Change lane |
| Small real jump | Up | Jump |
| Small crouch (shoulders drop) | Down | Roll |
