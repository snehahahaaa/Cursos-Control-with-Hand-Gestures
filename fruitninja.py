import cv2
import mediapipe as mp
import pyautogui
import time

pyautogui.PAUSE = 0
pyautogui.FAILSAFE = False

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

screen_w, screen_h = pyautogui.size()

window_name = "Fruit Ninja Finger Control"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
cv2.resizeWindow(window_name, 320, 240)
cv2.moveWindow(window_name, 1100, 40)

try:
    cv2.setWindowProperty(window_name, cv2.WND_PROP_TOPMOST, 1)
except:
    pass

mouse_down = False
prev_screen_x = 0
prev_screen_y = 0
smooth_factor = 0.7

print("Fruit Ninja finger control started")
print("Move your index finger to slice")
print("Press q to quit")

if not cap.isOpened():
    print("Camera could not be opened")
    exit()

while True:
    success, frame = cap.read()
    if not success:
        print("Could not read frame")
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb_frame)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            index_tip = hand_landmarks.landmark[8]
            x = index_tip.x
            y = index_tip.y

            h, w, _ = frame.shape
            cx, cy = int(x * w), int(y * h)
            cv2.circle(frame, (cx, cy), 8, (0, 255, 0), -1)

            screen_x = int(x * screen_w)
            screen_y = int(y * screen_h)

            # simple smoothing
            screen_x = int(prev_screen_x * smooth_factor + screen_x * (1 - smooth_factor))
            screen_y = int(prev_screen_y * smooth_factor + screen_y * (1 - smooth_factor))

            pyautogui.moveTo(screen_x, screen_y, duration=0)

            if not mouse_down:
                pyautogui.mouseDown()
                mouse_down = True

            prev_screen_x = screen_x
            prev_screen_y = screen_y
    else:
        if mouse_down:
            pyautogui.mouseUp()
            mouse_down = False

    cv2.imshow(window_name, frame)

    try:
        cv2.setWindowProperty(window_name, cv2.WND_PROP_TOPMOST, 1)
    except:
        pass

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

if mouse_down:
    pyautogui.mouseUp()

cap.release()
cv2.destroyAllWindows()