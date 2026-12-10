import cv2
import math
import mediapipe as mp
from pynput.mouse import Button, Controller
import pyautogui

mouse = Controller()

cap = cv2.VideoCapture(0)

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

(screen_width,screen_height) = pyautogui.size()

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

hands = mp_hands.Hands(min_detection_confidence=0.8,min_tracking_confidence=0.5)

tip_ids = [4,8,12,16,20]

pinch = False

def count_fingers(image,hand_landmarks,hand_no=0):
    global pinch
    
    if hand_landmarks:
        landmarks = hand_landmarks[hand_no].landmark

        fingers = []

        for lm_index in tip_ids:
            finger_tip_y = landmarks[lm_index].y
            finger_bottom_y = landmarks[lm_index-2].y

            if lm_index != 4:
                if finger_tip_y < finger_bottom_y:
                    fingers.append(1)

                if finger_tip_y > finger_bottom_y:
                    fingers.append(0)

        total_fingers = fingers.count(1)

        finger_tip_x = int((landmarks[8].x)*width)
        finger_tip_y = int((landmarks[8].y)*height)

        thumb_tip_x = int((landmarks[4].x)*width)
        thumb_tip_y = int((landmarks[4].y)*height)

        cv2.line(image,(finger_tip_x,finger_tip_y),(thumb_tip_x,thumb_tip_y),(255,0,0),2)

        center_x = int((finger_tip_x + thumb_tip_x)/2)
        center_y = int((finger_tip_y + thumb_tip_y)/2)

        cv2.circle(image,(center_x,center_y),2,(0,255,0),2)

        distance = math.sqrt(((finger_tip_x - thumb_tip_x)**2)+((finger_tip_y - thumb_tip_y)**2))

        print("Tamanho da tela do computador: ",screen_width,screen_height,"\nTamanho da janela de resultado: ",width,height)
        print("Posição do mouse: ",mouse.position,"\nPosição central da linha das pontas: ",center_x,center_y)

        relative_mouse_x = (center_x / width) * screen_width
        relative_mouse_y = (center_y / height) * screen_height

        mouse.position = (relative_mouse_x,relative_mouse_y)

        if distance > 40:
            if pinch == True:
                pinch = False
                mouse.release(Button.left)

        if distance <= 40:
            if pinch == False:
                pinch = True
                mouse.press(Button.left)

def draw_hand_landmarks(image,hand_landmarks):
    if hand_landmarks:
        for landmarks in hand_landmarks:
            mp_drawing.draw_landmarks(image,landmarks,mp_hands.HAND_CONNECTIONS)

while True:
    success, image = cap.read()

    if not success:
        print("Não foi possível capturar a imagem da câmera.")
        break

    image = cv2.flip(image, 1)

    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Importante para o processamento do MediaPipe
    image_rgb.flags.writeable = False
    results = hands.process(image_rgb)
    image_rgb.flags.writeable = True

    hand_landmarks = results.multi_hand_landmarks

    draw_hand_landmarks(image,hand_landmarks)
    count_fingers(image,hand_landmarks)

    cv2.imshow("Controlador de midia", image)
    
    key = cv2.waitKey(1) & 0xFF
    
    if key == 27: #27 --> Tecla "Esc"
        break

hands.close()
cap.release()
cv2.destroyAllWindows()