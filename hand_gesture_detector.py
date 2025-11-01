"""
Hand Gesture Detector with Real-time Visual Effects

This program uses OpenCV and MediaPipe to detect hand landmarks and apply
different visual effects based on the number of fingers raised.

Author: Generated for hand gesture detection project
Date: 2024
"""

import cv2
import numpy as np
import mediapipe as mp
from datetime import datetime


class HandGestureDetector:
    """Detects hand gestures and applies visual effects to camera feed."""

    def __init__(self):
        """Initialize the hand gesture detector."""
        # Initialize MediaPipe Hands
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,  # Detect only one hand
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.mp_draw = mp.solutions.drawing_utils

        # Initialize camera
        self.cap = cv2.VideoCapture(0)

        # Frame stabilization variables
        self.current_finger_count = 0
        self.previous_finger_count = 0  # Track previous state for transitions
        self.finger_count_history = []
        self.history_size = 5  # Number of frames to consider for smoothing

        # Screenshot counter
        self.screenshot_counter = 1

    def count_fingers(self, landmarks):
        """
        Count the number of raised fingers based on hand landmarks.

        Args:
            landmarks: Hand landmarks from MediaPipe

        Returns:
            int: Number of raised fingers (0-5)
        """
        # List of finger tip landmarks
        finger_tips = [
            self.mp_hands.HandLandmark.INDEX_FINGER_TIP,
            self.mp_hands.HandLandmark.MIDDLE_FINGER_TIP,
            self.mp_hands.HandLandmark.RING_FINGER_TIP,
            self.mp_hands.HandLandmark.PINKY_TIP
        ]
        finger_pips = [
            self.mp_hands.HandLandmark.INDEX_FINGER_PIP,
            self.mp_hands.HandLandmark.MIDDLE_FINGER_PIP,
            self.mp_hands.HandLandmark.RING_FINGER_PIP,
            self.mp_hands.HandLandmark.PINKY_PIP
        ]

        # Count fingers (excluding thumb which is more complex)
        finger_count = 0

        # Check if fingers are raised
        for tip, pip in zip(finger_tips, finger_pips):
            # Finger is raised if tip is above pip
            if landmarks.landmark[tip].y < landmarks.landmark[pip].y:
                finger_count += 1

        # Check thumb separately (for right hand: thumb to the right means raised)
        # Get wrist and thumb landmarks
        wrist = landmarks.landmark[self.mp_hands.HandLandmark.WRIST]
        thumb_tip = landmarks.landmark[self.mp_hands.HandLandmark.THUMB_TIP]
        thumb_ip = landmarks.landmark[self.mp_hands.HandLandmark.THUMB_IP]

        # Determine if thumb is raised
        # For thumb: check if it's to the right (or left) of the wrist
        # For a raised thumb, tip x should be further from wrist than IP
        if abs(thumb_tip.x - wrist.x) > abs(thumb_ip.x - wrist.x):
            finger_count += 1

        return finger_count

    def apply_blur_filter(self, frame):
        """
        Apply blur filter to the frame.

        Args:
            frame: Input frame

        Returns:
            np.ndarray: Blurred frame
        """
        return cv2.GaussianBlur(frame, (21, 21), 0)

    def apply_color_filter(self, frame):
        """
        Apply warm/red color filter to the frame.

        Args:
            frame: Input frame

        Returns:
            np.ndarray: Color-filtered frame
        """
        # Create a warm/red tint overlay
        overlay = frame.copy()
        overlay[:, :, 0] = np.clip(overlay[:, :, 0] * 0.5, 0, 255)  # Reduce blue
        overlay[:, :, 1] = np.clip(overlay[:, :, 1] * 1.2, 0, 255)  # Increase green slightly
        overlay[:, :, 2] = np.clip(overlay[:, :, 2] * 1.5, 0, 255)  # Increase red

        # Blend with original
        result = cv2.addWeighted(frame, 0.7, overlay, 0.3, 0)
        return result

    def apply_grayscale_filter(self, frame):
        """
        Convert frame to grayscale.

        Args:
            frame: Input frame

        Returns:
            np.ndarray: Grayscale frame
        """
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    def apply_cartoon_filter(self, frame):
        """
        Apply cartoon/sketch effect to the frame.

        Args:
            frame: Input frame

        Returns:
            np.ndarray: Cartoon-effect frame
        """
        # Convert to gray
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Apply median blur
        gray_blur = cv2.medianBlur(gray, 5)

        # Create edge mask
        edges = cv2.adaptiveThreshold(
            gray_blur, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9
        )

        # Color quantization
        color = cv2.bilateralFilter(frame, 9, 300, 300)

        # Combine edge mask with color
        cartoon = cv2.bitwise_and(color, color, mask=edges)

        return cartoon

    def save_screenshot(self, frame):
        """
        Save a screenshot of the current frame.

        Args:
            frame: Input frame

        Returns:
            str: Path to saved screenshot
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}_{self.screenshot_counter}.jpg"
        cv2.imwrite(filename, frame)
        self.screenshot_counter += 1
        return filename

    def stable_finger_count(self, finger_count):
        """
        Stabilize finger count detection by averaging over multiple frames.

        Args:
            finger_count: Current finger count

        Returns:
            int: Stabilized finger count
        """
        # Add current count to history
        self.finger_count_history.append(finger_count)

        # Keep only recent history
        if len(self.finger_count_history) > self.history_size:
            self.finger_count_history.pop(0)

        # Return most common count in history (for stability)
        return max(set(self.finger_count_history), key=self.finger_count_history.count)

    def apply_effect(self, frame, finger_count):
        """
        Apply visual effect based on finger count.

        Args:
            frame: Input frame
            finger_count: Number of fingers raised

        Returns:
            tuple: (modified frame, effect description)
        """
        effects = {
            0: (frame, "Normal View"),
            1: (self.apply_blur_filter(frame), "Blur Filter"),
            2: (self.apply_color_filter(frame), "Color Filter (Warm Tint)"),
            3: (self.apply_grayscale_filter(frame), "Grayscale"),
            4: (self.apply_cartoon_filter(frame), "Cartoon Effect"),
            5: (frame, "Capture Screenshot")  # Manual screenshot while on a filter
        }

        return effects.get(finger_count, (frame, "Unknown"))

    def run(self):
        """Main loop to capture video and apply effects."""
        print("Hand Gesture Detector Started!")
        print("Instructions:")
        print("  - Show 0 fingers: Normal view")
        print("  - Show 1 finger: Blur filter (auto-screenshot)")
        print("  - Show 2 fingers: Warm color filter (auto-screenshot)")
        print("  - Show 3 fingers: Grayscale (auto-screenshot)")
        print("  - Show 4 fingers: Cartoon effect (auto-screenshot)")
        print("  - Show 5 fingers: Take screenshot while on a filter")
        print("  - Press 'q' to quit")
        print("\nStarting camera...")

        while True:
            # Read frame from camera
            ret, frame = self.cap.read()
            if not ret:
                print("Error: Could not read frame from camera")
                break

            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)

            # Convert BGR to RGB for MediaPipe
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            # Process frame with MediaPipe
            results = self.hands.process(rgb_frame)

            # Get finger count
            finger_count = 0
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    # Draw hand landmarks (optional, for visualization)
                    self.mp_draw.draw_landmarks(
                        frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS
                    )

                    # Count fingers
                    finger_count = self.count_fingers(hand_landmarks)

            # Stabilize finger count to avoid flickering
            stable_count = self.stable_finger_count(finger_count)

            # Apply effect based on finger count
            modified_frame, effect_name = self.apply_effect(frame, stable_count)

            # Take screenshot when entering a filter mode (transitioning to 1-4 fingers)
            # or when showing 5 fingers while focused on a filter
            if stable_count in [1, 2, 3, 4] and self.previous_finger_count != stable_count:
                # Entering a filter - take screenshot
                filename = self.save_screenshot(modified_frame)
                print(f"Screenshot saved (entering filter {stable_count}): {filename}")
            elif stable_count == 5 and self.current_finger_count != 5 and self.previous_finger_count != 0:
                # Showing 5 fingers while on a filter - take screenshot
                filename = self.save_screenshot(modified_frame)
                print(f"Screenshot saved (focus on filter): {filename}")

            # Update previous and current finger count
            self.previous_finger_count = self.current_finger_count
            self.current_finger_count = stable_count

            # Add overlay text showing current mode and finger count
            cv2.putText(
                modified_frame,
                f"Fingers: {stable_count} | Effect: {effect_name}",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            # Add instructions
            cv2.putText(
                modified_frame,
                "Press 'q' to quit",
                (10, modified_frame.shape[0] - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (255, 255, 255),
                1
            )

            # Display the frame
            cv2.imshow("Hand Gesture Detector", modified_frame)

            # Break loop on 'q' press
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("\nExiting...")
                break

        # Cleanup
        self.cap.release()
        cv2.destroyAllWindows()
        print("Program closed successfully.")


def main():
    """Main entry point for the application."""
    try:
        detector = HandGestureDetector()
        detector.run()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
    except Exception as e:
        print(f"An error occurred: {str(e)}")


if __name__ == "__main__":
    main()

