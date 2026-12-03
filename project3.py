import cv2
import mediapipe as mp
import math

# Initialize MediaPipe Hand model
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Function to check if a finger is open
def is_finger_open(landmarks, finger_landmark_indices):
    base = landmarks[finger_landmark_indices[0]]
    tip = landmarks[finger_landmark_indices[1]]
    return tip.y < base.y

# Function to calculate Euclidean distance between two landmarks
def distance(point1, point2):
    return math.hypot(point1.x - point2.x, point1.y - point2.y)

# Open the camera
camera = cv2.VideoCapture(0)

# Create a resizable window
cv2.namedWindow('Hand Detection', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Hand Detection', 800, 600)

# Load example projection image (OK sign)
example_projection_image = cv2.imread("WhatsApp Image 2025-04-06 at 01.10.23_87ea39a3.jpg")
example_projection_image = cv2.resize(example_projection_image, (75, 150))

while camera.isOpened():
    ret, frame = camera.read()
    if not ret:
        break

    # Flip the frame horizontally for a mirror effect
    frame = cv2.flip(frame, 1)

    # Convert the frame to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process the frame with MediaPipe Hands
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            landmarks = hand_landmarks.landmark

            # Landmark positions for fingers
            thumb_tip = landmarks[4]
            index_tip = landmarks[8]
            middle_open = is_finger_open(landmarks, [9, 12])
            ring_open = is_finger_open(landmarks, [13, 16])
            pinky_open = is_finger_open(landmarks, [17, 20])

            # Measure distance between thumb and index tip
            thumb_index_distance = distance(thumb_tip, index_tip)

            # Check "OK" projection
            if thumb_index_distance < 0.05 and middle_open and ring_open and pinky_open:
                text_annotation = "Correct Projection: OK Sign!"
            else:
                text_annotation = "Wrong Projection"

            cv2.putText(frame, text_annotation, (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                        0.6, (0, 255, 0), 2)

    # Show the reference image
    frame[40:190, 10:85] = example_projection_image

    # Display the result
    cv2.imshow('Hand Detection', frame)

    if cv2.waitKey(10) & 0xFF == 27:  # ESC key to exit
        break

# Cleanup
camera.release()
cv2.destroyAllWindows()
