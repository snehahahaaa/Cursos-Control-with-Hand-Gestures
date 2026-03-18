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

window_name = "Temple Run Finger Control"

cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
cv2.resizeWindow(window_name, 320, 240)
cv2.moveWindow(window_name, 1100, 40)

try:
    cv2.setWindowProperty(window_name, cv2.WND_PROP_TOPMOST, 1)
except:
    pass

prev_x = None
prev_y = None
last_action_time = 0
action_cooldown = 0.10
move_threshold = 0.02

def press_key(key):
    pyautogui.keyDown(key)
    time.sleep(0.01)
    pyautogui.keyUp(key)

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
    current_time = time.time()

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            index_up = hand_landmarks.landmark[8].y < hand_landmarks.landmark[6].y
            middle_up = hand_landmarks.landmark[12].y < hand_landmarks.landmark[10].y

            index_tip = hand_landmarks.landmark[8]
            x = index_tip.x
            y = index_tip.y

            h, w, _ = frame.shape
            cx, cy = int(x * w), int(y * h)
            cv2.circle(frame, (cx, cy), 8, (0, 255, 0), -1)

            if current_time - last_action_time > action_cooldown:
                # jump = index + middle finger up
                if index_up and middle_up:
                    press_key("up")
                    last_action_time = current_time

                # left / right / slide by index movement
                elif prev_x is not None and prev_y is not None:
                    dx = x - prev_x
                    dy = y - prev_y

                    if abs(dx) > abs(dy):
                        if dx > move_threshold:
                            press_key("right")
                            last_action_time = current_time
                        elif dx < -move_threshold:
                            press_key("left")
                            last_action_time = current_time
                    else:
                        if dy > move_threshold:
                            press_key("down")
                            last_action_time = current_time

            prev_x = x
            prev_y = y
    else:
        prev_x = None
        prev_y = None

    cv2.imshow(window_name, frame)

    try:
        cv2.setWindowProperty(window_name, cv2.WND_PROP_TOPMOST, 1)
    except:
        pass

    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()