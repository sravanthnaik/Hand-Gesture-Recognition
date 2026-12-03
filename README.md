# Hand Gesture Recognition Using Python

## Project Overview

This project uses computer vision to detect hand gestures in real time through a webcam. It is developed using Python, OpenCV, and MediaPipe.

The program detects hand landmarks, checks whether individual fingers are open or closed, and compares the detected hand position with predefined gesture patterns. It displays the result on the webcam window and shows a reference image for the expected gesture.

## Features

- Real-time hand detection using a webcam.
- Hand landmark detection and visualization using MediaPipe.
- Finger status checking (open or closed).
- Gesture matching with predefined hand positions.
- On-screen feedback showing whether the detected gesture matches the expected gesture.
- Reference gesture image displayed alongside the webcam feed.

## Gestures Included

The project contains separate Python scripts for the following gestures:

| Python file | Gesture | Detection rule |
|---|---|---|
| `project.py` | Thumbs Up | Thumb open; other fingers closed |
| `project1.py` | Rock and Roll | Index and pinky open; other fingers closed |
| `project2.py` | Peace Sign | Index and middle fingers open; other fingers closed |
| `project3.py` | OK Sign | Thumb and index fingertips close together; middle, ring, and pinky fingers open |
| `project4.py` | Open Hand | All five fingers open |

Each script checks one gesture independently.

## Technologies Used

- **Python** – Main programming language.
- **OpenCV** – Captures webcam video, processes frames, and displays the output.
- **MediaPipe Hands** – Detects hand landmarks and hand connections.
- **Math** – Calculates the distance between landmarks for OK-sign detection.

## Project Structure

```text
Hand-Gesture-Recognition-Using-Python/
│
├── project.py
├── project1.py
├── project2.py
├── project3.py
├── project4.py
│
├── DC Report (3) (1).pdf
├── WhatsApp Image 2025-04-04 at 15.04.46_178a1a00.jpg
├── WhatsApp Image 2025-04-06 at 01.10.23_87ea39a3.jpg
├── hand-rock-n-roll-sign-gesture-icon-baby-84817451.jpg
├── open-hand-20965208.jpg
├── peace-hand-two-finger-sign-photo-image-png.png
│
└── proof of hand gesture recognition.mp4
```

## Requirements

- Python 3.8 or a compatible Python version supported by your installed MediaPipe release.
- A working webcam.
- Required Python libraries:
  - OpenCV
  - MediaPipe

## Installation

1. Clone or download this repository.

```bash
git clone <your-repository-url>
```

2. Open the project folder in VS Code or a terminal.

3. Install the required libraries.

```bash
pip install opencv-python mediapipe
```

If installation fails, check the Python version supported by the MediaPipe release you are installing.

## How to Run

Make sure your webcam is connected and the reference images are present in the project folder.

Run any one of the following commands:

**Thumbs Up**
```bash
python project.py
```

**Rock and Roll**
```bash
python project1.py
```

**Peace Sign**
```bash
python project2.py
```

**OK Sign**
```bash
python project3.py
```

**Open Hand**
```bash
python project4.py
```

The webcam window will open and show the detected hand landmarks. Place your hand in front of the camera and perform the gesture expected by the selected script.

Press the **Esc** key to close the webcam window and stop the program.

## How It Works

1. The program opens the webcam using OpenCV.
2. Each captured frame is flipped horizontally and converted from BGR to RGB.
3. MediaPipe Hands processes the frame and detects hand landmarks.
4. The program checks finger positions to identify which fingers are open or closed.
5. For the OK sign, it also calculates the distance between the thumb tip and index fingertip.
6. The detected hand position is compared with the expected gesture.
7. The result is displayed on the webcam frame.

## Notes

- Run each Python file separately to test its corresponding gesture.
- Keep the reference image files in the same folder as the Python scripts because the scripts load them using their filenames.
- The detection is based on landmark-position rules, so results can vary with hand orientation, camera angle, lighting, and distance from the camera.
- The current implementation displays a correct or wrong projection message; it is not a general-purpose classifier for every possible hand gesture.

## Future Improvements

- Recognize multiple gestures from a single application.
- Add more hand gestures.
- Improve detection for different hand orientations.
- Add gesture-based controls for applications.
- Build a simple graphical user interface.

## Author

**Your Name**

## License

This project is available for educational and learning purposes. Add a license file if you intend to distribute it under a specific open-source license.
n
