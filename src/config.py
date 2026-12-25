"""Tuning values for the notebook-inspired gesture state machine."""

# Body landmarks with a lower visibility score are ignored.
MIN_LANDMARK_VISIBILITY = 0.55

# Hands must be joined for ten consecutive frames to start play.
START_GESTURE_FRAMES = 10

# The notebook compares shoulder positions with the image midpoint.
IMAGE_CENTER_X = 0.5

# The notebook uses asymmetric pixel thresholds from the initial shoulder line.
# Image Y grows downward: a smaller value means jumping and a larger value
# means crouching/rolling.
JUMP_VERTICAL_THRESHOLD_PIXELS = 15
ROLL_VERTICAL_THRESHOLD_PIXELS = 100

HANDS_JOINED_DISTANCE_PIXELS = 130

# A deliberately conservative delay between emitted game keys.
ACTION_COOLDOWN_SECONDS = 0.45
