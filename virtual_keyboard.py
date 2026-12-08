import cv2
import mediapipe as mp
from pynput.keyboard import Key,KeyCode,Controller

keyboard = Controller()
cap = cv2.VideoCapture(0)

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

hands = mp_hands.Hands(min_detection_confidence=0.8,min_tracking_confidence=0.5)

tip_ids = [4,8,12,16,20]

state = None

def count_fingers(image,hand_landmarks,hand_no=0):
    global state

    if not hand_landmarks:
        return 0
    
    landmarks = hand_landmarks[hand_no].landmark
    fingers = []
    
    for lm_index in tip_ids:
        finger_tip_y = landmarks[lm_index].y
        finger_bottom_y = landmarks[lm_index-2].y
        
        if lm_index != 4:
            if finger_tip_y < finger_bottom_y:
                fingers.append(1)            
            else:
                fingers.append(0)
    
    total_fingers = fingers.count(1)
    
    if total_fingers == 4:
        state = "Play"

    if total_fingers == 0 and state == "Play":
        state = "Pause"
        #keyboard.press(Key.space)
        keyboard.press(KeyCode.from_char("k"))
        keyboard.release(KeyCode.from_char("k"))

    finger_tip_x = (landmarks[8].x)*width

    if total_fingers == 1:
        if finger_tip_x < width - 450:
            print("Reproduzir para trás")
            keyboard.press(Key.left)

        if finger_tip_x > width - 150:
            print("Reproduzir para frente")
            keyboard.press(Key.right)

    #return total_fingers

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

    if hand_landmarks:
        print(f"Mãos detectadas: {len(hand_landmarks)}")

        draw_hand_landmarks(image, hand_landmarks)

        total_fingers = count_fingers(image, hand_landmarks)

    else:
        print("Nenhuma mão detectada.")

    cv2.imshow("Controlador de midia", image)

    key = cv2.waitKey(1) & 0xFF

    if key == 27: #27 --> Tecla "Esc"
        break

hands.close()
cap.release()
cv2.destroyAllWindows()