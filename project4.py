import cv2
import mediapipe as mp

# Initialize MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Function to check if a finger is open
def is_finger_open(landmarks, base_id, tip_id):
    return landmarks[tip_id].y < landmarks[base_id].y

# Start camera
camera = cv2.VideoCapture(0)

# Resizable window
cv2.namedWindow('Hand Detection', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Hand Detection', 800, 600)

# Expected projection: Open Hand (all fingers open)
expected_projection = {
    'thumb': 'open',
    'index': 'open',
    'middle': 'open',
    'ring': 'open',
    'pinky': 'open'
}

# Load and resize the reference image
example_projection_image = cv2.imread("open-hand-20965208.jpg")  # Update with your actual filename
example_projection_image = cv2.resize(example_projection_image, (75, 150))

while camera.isOpened():
    ret, frame = camera.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    # Default finger status
    finger_status = {
        'thumb': 'closed',
        'index': 'closed',
        'middle': 'closed',
        'ring': 'closed',
        'pinky': 'closed'
    }

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            landmarks = hand_landmarks.landmark

            # Check each finger
            if is_finger_open(landmarks, 1, 4):
                finger_status['thumb'] = 'open'
            if is_finger_open(landmarks, 5, 8):
                finger_status['index'] = 'open'
            if is_finger_open(landmarks, 9, 12):
                finger_status['middle'] = 'open'
            if is_finger_open(landmarks, 13, 16):
                finger_status['ring'] = 'open'
            if is_finger_open(landmarks, 17, 20):
                finger_status['pinky'] = 'open'

            # Compare with expected projection
            if finger_status == expected_projection:
                text_annotation = "Correct Projection"
            else:
                text_annotation = "Wrong Projection"

            cv2.putText(frame, text_annotation, (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                        0.6, (0, 255, 0), 2)

    # Overlay reference image
    frame[40:190, 10:85] = example_projection_image

    cv2.imshow('Hand Detection', frame)
    if cv2.waitKey(10) == 27:  # ESC to exit
        break

# Cleanup
camera.release()
cv2.destroyAllWindows()
