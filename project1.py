import cv2
import mediapipe as mp

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Function to check if a finger is open (for index, middle, ring, pinky)
def is_finger_open(landmarks, base_index, tip_index):
    return landmarks[tip_index].y < landmarks[base_index].y

# Open camera
camera = cv2.VideoCapture(0)

# Create a resizable window
cv2.namedWindow('Hand Detection', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Hand Detection', 800, 600)

# Expected "rock and roll" hand gesture
expected_projection = {
    'thumb': 'closed',
    'index': 'open',
    'middle': 'closed',
    'ring': 'closed',
    'pinky': 'open'
}

# Load example image
example_projection_image = cv2.imread("hand-rock-n-roll-sign-gesture-icon-baby-84817451.jpg")
example_projection_image = cv2.resize(example_projection_image, (75, 150))

while camera.isOpened():
    ret, frame = camera.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    # Initialize default finger status
    finger_status = {
        'thumb': 'closed',
        'index': 'closed',
        'middle': 'closed',
        'ring': 'closed',
        'pinky': 'closed'
    }

    if results.multi_hand_landmarks:
        for hand_landmarks, handedness in zip(results.multi_hand_landmarks, results.multi_handedness):
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            landmarks = hand_landmarks.landmark
            label = handedness.classification[0].label  # 'Left' or 'Right'

            # Thumb logic (x-axis based, direction depends on hand)
            if label == 'Right':
                if landmarks[4].x < landmarks[3].x:
                    finger_status['thumb'] = 'open'
            else:  # Left hand
                if landmarks[4].x > landmarks[3].x:
                    finger_status['thumb'] = 'open'

            # Other fingers (y-axis)
            if is_finger_open(landmarks, 5, 8):
                finger_status['index'] = 'open'
            if is_finger_open(landmarks, 9, 12):
                finger_status['middle'] = 'open'
            if is_finger_open(landmarks, 13, 16):
                finger_status['ring'] = 'open'
            if is_finger_open(landmarks, 17, 20):
                finger_status['pinky'] = 'open'

            print("Finger status:", finger_status)

            # Check if the projection matches expected gesture
            if finger_status == expected_projection:
                text_annotation = "Correct Projection"
            else:
                text_annotation = "Wrong Projection"

            # Annotate the frame
            cv2.putText(frame, text_annotation, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    # Overlay example image
    frame[40:190, 10:85] = example_projection_image

    # Show frame
    cv2.imshow('Hand Detection', frame)

    if cv2.waitKey(10) & 0xFF == 27:  # ESC key to exit
        break

# Release resources
camera.release()
cv2.destroyAllWindows()
