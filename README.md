# Cursor-Control-with-Hand-Gestures

A Python-based hand gesture control project that uses your webcam to detect hand movements and finger gestures in real time. This project includes multiple scripts for controlling the mouse and playing games like **Temple Run** and **Fruit Ninja** using only hand gestures.

## Features

- Real-time hand tracking using **MediaPipe**
- Webcam-based gesture recognition with **OpenCV**
- Mouse control using finger movement
- Single click and double click using pinch gesture
- Scroll control using finger gestures
- Screenshot capture using hand pose
- Temple Run control using hand movement
- Fruit Ninja slicing using index finger tracking

---

## Project Files

### `main.py`
Main hand gesture mouse controller.

It includes:
- Cursor movement using index finger
- Single click using thumb-index pinch
- Double click detection
- Scroll mode
- Screenshot capture

### `templerun.py`
Gesture controller for **Temple Run**.

Controls:
- **Jump** → index finger + middle finger up
- **Move left** → move hand left
- **Move right** → move hand right
- **Slide** → move hand downward

### `fruitninja.py`
Gesture controller for **Fruit Ninja**.

Features:
- Move index finger to control the cursor
- Automatically holds mouse down while hand is detected
- Smooth cursor movement for slicing effect

### `util.py`
Helper functions for:
- angle calculation
- distance calculation between landmarks

### `requirements.txt`
Contains the Python libraries needed to run the project.

---

## Technologies Used

- Python
- OpenCV
- MediaPipe
- PyAutoGUI
- NumPy
- Pynput
