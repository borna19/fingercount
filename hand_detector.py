import cv2
import mediapipe as mp

class HandDetector:

    def __init__(self):

        self.mp_hands = mp.solutions.hands

        self.hands = self.mp_hands.Hands(
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

        self.mp_draw = mp.solutions.drawing_utils

    def count_fingers(self, frame):

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        result = self.hands.process(rgb)

        total_fingers = 0

        if result.multi_hand_landmarks and result.multi_handedness:

            for hand_landmarks, hand_label in zip(
                result.multi_hand_landmarks,
                result.multi_handedness
            ):

                self.mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    self.mp_hands.HAND_CONNECTIONS
                )

                label = hand_label.classification[0].label

                landmarks = hand_landmarks.landmark

                finger_count = 0

                tips = [4, 8, 12, 16, 20]

                # Thumb
                if label == "Right":
                    if landmarks[tips[0]].x < landmarks[tips[0] - 1].x:
                        finger_count += 1
                else:
                    if landmarks[tips[0]].x > landmarks[tips[0] - 1].x:
                        finger_count += 1

                # Other Fingers
                for tip in tips[1:]:
                    if landmarks[tip].y < landmarks[tip - 2].y:
                        finger_count += 1

                total_fingers += finger_count

        return frame, total_fingers