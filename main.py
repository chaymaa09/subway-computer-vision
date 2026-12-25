"""Entry point for the gesture-controlled game prototype."""

from src.action_controller import ActionController
from src.pose_measurements import measurement_from_landmarks
from src.camera import Camera
from src.gesture_detector import Action, GamePoseDetector
from src.overlay import draw_status
from src.pose_tracker import PoseTracker


WINDOW_NAME = "Gesture Controller - Pose Preview"


def main() -> None:
    """Run the notebook-inspired pose detector and browser key controller."""
    camera = Camera()
    tracker = PoseTracker()
    detector = GamePoseDetector()
    controller = ActionController()
    mirrored = True
    current_action = Action.NONE

    try:
        while True:
            frame = camera.read()
            if mirrored:
                frame = camera.mirror(frame)

            result = tracker.process(frame)
            annotated = tracker.draw_landmarks(frame, result)

            if result.pose_landmarks:
                measurement = measurement_from_landmarks(
                    result.pose_landmarks.landmark,
                    frame_width=frame.shape[1],
                    frame_height=frame.shape[0],
                )
                if measurement:
                    current_action = detector.update(measurement)
                    if current_action is Action.START:
                        controller.arm()
                        print("Start gesture recognized: tracking is active. Click Poki to focus the game.")
                    if current_action is not Action.NONE:
                        key_sent = controller.send(current_action)
                        delivery = "key sent" if key_sent else "preview only"
                        print(f"Detected movement: {current_action.value} ({delivery})")
                else:
                    current_action = Action.NONE

            draw_status(
                annotated,
                pose_detected=result.pose_landmarks is not None,
                mirrored=mirrored,
                fps=camera.fps,
                started=detector.started,
                hands_joined_frames=detector.hands_joined_frames,
                armed=controller.armed,
                detected_action=current_action.value,
                horizontal_position=detector.horizontal_position,
                lane_index=detector.lane_index,
                vertical_offset=detector.vertical_offset,
            )
            camera.show(WINDOW_NAME, annotated)

            key = camera.wait_key(1)
            if key in (27, ord("q"), ord("Q")):
                break
            if key in (ord("m"), ord("M")):
                mirrored = not mirrored
            if key in (ord("r"), ord("R")):
                detector.reset()
                controller.armed = False
            if key in (ord("g"), ord("G")) and detector.started:
                controller.toggle_armed()
    finally:
        tracker.close()
        camera.close()


if __name__ == "__main__":
    main()
