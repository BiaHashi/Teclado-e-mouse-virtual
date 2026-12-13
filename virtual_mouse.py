# Importa o OpenCV, que permite usar a câmera e trabalhar com imagens.
import cv2

# Importa o módulo math, que disponibiliza funções matemáticas.
# Neste código, será utilizado para calcular a distância entre dois pontos.
import math

# Importa o MediaPipe, que permite detectar e rastrear os pontos das mãos.
# "mp" é um apelido para escrever menos.
import mediapipe as mp

# Importa ferramentas da biblioteca pynput para controlar o mouse.
# Button = permite acessar os botões do mouse.
# Controller = permite controlar a posição e os cliques do mouse.
from pynput.mouse import Button, Controller

# Importa o PyAutoGUI, que permite automatizar ações no computador.
# Neste código, será utilizado para obter as dimensões da tela.
import pyautogui


# Cria um objeto responsável por controlar o mouse virtualmente.
mouse = Controller()


# Liga a câmera de número 0 (normalmente a webcam principal).
cap = cv2.VideoCapture(0)


# Obtém a largura das imagens capturadas pela câmera.
# CAP_PROP_FRAME_WIDTH = propriedade da largura do frame.
# int() converte o valor retornado para um número inteiro.
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))

# Obtém a altura das imagens capturadas pela câmera.
# CAP_PROP_FRAME_HEIGHT = propriedade da altura do frame.
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))


# Obtém as dimensões da tela principal do computador.
# size() retorna dois valores: largura e altura.
# screen_width = largura da tela em pixels.
# screen_height = altura da tela em pixels.
(screen_width,screen_height) = pyautogui.size()


# Acessa a ferramenta do MediaPipe responsável pela detecção de mãos.
mp_hands = mp.solutions.hands

# Acessa a ferramenta responsável por desenhar pontos e linhas nas mãos.
mp_drawing = mp.solutions.drawing_utils


# Configura o detector de mãos.
# Exige confiança mínima de 80% para detectar uma mão.
# Exige confiança mínima de 50% para rastrear a mão.
hands = mp_hands.Hands(min_detection_confidence=0.8,min_tracking_confidence=0.5)


# Guarda os IDs dos pontos das pontas dos cinco dedos.
# 4 = polegar, 8 = indicador, 12 = médio,
# 16 = anelar, 20 = mindinho.
tip_ids = [4,8,12,16,20]


# Cria uma variável para armazenar o estado do gesto de pinça.
# Pinch significa "pinça" (aproximação do polegar e do indicador).
# False = gesto de pinça não ativado.
# True = gesto de pinça ativado.
pinch = False


# Cria uma função para analisar os dedos e controlar o mouse.
# image = imagem capturada pela câmera.
# hand_landmarks = pontos das mãos encontradas.
# hand_no = índice da mão que será analisada.
# O valor padrão 0 representa a primeira mão detectada.
def count_fingers(image,hand_landmarks,hand_no=0):

    # Permite acessar e modificar a variável pinch
    # que foi criada fora da função.
    global pinch


    # Verifica se pelo menos uma mão foi encontrada.
    if hand_landmarks:

        # Pega os 21 pontos de referência da mão escolhida.
        # Cada ponto possui as coordenadas x, y e z.
        landmarks = hand_landmarks[hand_no].landmark


        # Cria uma lista vazia para guardar o estado dos dedos.
        # 1 = dedo aberto.
        # 0 = dedo fechado.
        fingers = []


        # Percorre os IDs das pontas dos cinco dedos.
        for lm_index in tip_ids:

            # Pega a coordenada vertical da ponta do dedo.
            finger_tip_y = landmarks[lm_index].y

            # Pega a coordenada vertical de uma articulação do dedo.
            # lm_index-2 localiza o ponto utilizado para comparação.
            finger_bottom_y = landmarks[lm_index-2].y


            # Verifica se o dedo analisado NÃO é o polegar.
            # O ID 4 representa a ponta do polegar.
            if lm_index != 4:

                # Verifica se a ponta do dedo está acima da articulação.
                # Nas imagens, o eixo Y aumenta de cima para baixo.
                if finger_tip_y < finger_bottom_y:

                    # Adiciona 1 à lista, indicando dedo aberto.
                    fingers.append(1)


                # Verifica se a ponta do dedo está abaixo da articulação.
                if finger_tip_y > finger_bottom_y:

                    # Adiciona 0 à lista, indicando dedo fechado.
                    fingers.append(0)


        # Conta quantas vezes o número 1 aparece na lista.
        # O resultado representa a quantidade de dedos levantados,
        # desconsiderando o polegar.
        total_fingers = fingers.count(1)


        # Obtém a posição horizontal da ponta do dedo indicador.
        # O ID 8 representa a ponta do indicador.
        # Multiplica a coordenada normalizada pela largura da imagem
        # para obter a posição em pixels.
        finger_tip_x = int((landmarks[8].x)*width)

        # Obtém a posição vertical da ponta do indicador em pixels.
        finger_tip_y = int((landmarks[8].y)*height)


        # Obtém a posição horizontal da ponta do polegar em pixels.
        # O ID 4 representa a ponta do polegar.
        thumb_tip_x = int((landmarks[4].x)*width)

        # Obtém a posição vertical da ponta do polegar em pixels.
        thumb_tip_y = int((landmarks[4].y)*height)


        # Desenha uma linha ligando a ponta do indicador à do polegar.
        # image = imagem na qual a linha será desenhada.
        # Primeiro par de coordenadas = ponto inicial da linha.
        # Segundo par de coordenadas = ponto final da linha.
        # (255,0,0) = cor azul no formato BGR.
        # 2 = espessura da linha em pixels.
        cv2.line(image,(finger_tip_x,finger_tip_y),(thumb_tip_x,thumb_tip_y),(255,0,0),2)


        # Calcula a coordenada horizontal do ponto central da linha.
        # Soma as duas coordenadas X e divide o resultado por 2.
        center_x = int((finger_tip_x + thumb_tip_x)/2)

        # Calcula a coordenada vertical do ponto central da linha.
        # Soma as duas coordenadas Y e divide o resultado por 2.
        center_y = int((finger_tip_y + thumb_tip_y)/2)


        # Desenha um círculo verde no ponto central da linha.
        # (center_x,center_y) = coordenadas do centro do círculo.
        # 2 = raio do círculo em pixels.
        # (0,255,0) = cor verde no formato BGR.
        # Último valor 2 = espessura do círculo.
        cv2.circle(image,(center_x,center_y),2,(0,255,0),2)


        # Calcula a distância entre as pontas do indicador e do polegar.
        # Utiliza a fórmula da distância euclidiana.
        # finger_tip_x - thumb_tip_x = diferença horizontal.
        # finger_tip_y - thumb_tip_y = diferença vertical.
        # **2 = eleva um número ao quadrado.
        # math.sqrt() = calcula a raiz quadrada.
        # O resultado representa a distância entre os dedos em pixels.
        distance = math.sqrt(((finger_tip_x - thumb_tip_x)**2)+((finger_tip_y - thumb_tip_y)**2))


        # Mostra as dimensões da tela do computador
        # e as dimensões da imagem capturada pela câmera.
        # "\n" realiza uma quebra de linha no terminal.
        print("Tamanho da tela do computador: ",screen_width,screen_height,"\nTamanho da janela de resultado: ",width,height)

        # Mostra a posição atual do mouse na tela
        # e a posição central da linha entre os dois dedos.
        # mouse.position retorna as coordenadas atuais do cursor.
        print("Posição do mouse: ",mouse.position,"\nPosição central da linha das pontas: ",center_x,center_y)


        # Converte a posição horizontal do centro da linha
        # para uma posição proporcional na tela do computador.
        # center_x / width = posição horizontal proporcional na imagem.
        # Multiplica essa proporção pela largura da tela.
        relative_mouse_x = (center_x / width) * screen_width

        # Converte a posição vertical do centro da linha
        # para uma posição proporcional na tela do computador.
        # center_y / height = posição vertical proporcional na imagem.
        # Multiplica essa proporção pela altura da tela.
        relative_mouse_y = (center_y / height) * screen_height


        # Move o cursor do mouse para as coordenadas calculadas.
        # Dessa forma, o movimento da mão controla o movimento do mouse.
        mouse.position = (relative_mouse_x,relative_mouse_y)


        # Verifica se a distância entre os dedos é maior que 40 pixels.
        # Nesse caso, considera que o gesto de pinça está aberto.
        if distance > 40:

            # Verifica se o gesto de pinça estava ativado anteriormente.
            if pinch == True:

                # Altera o estado da pinça para desativado.
                pinch = False

                # Libera o botão esquerdo do mouse.
                # release() significa "liberar" ou "soltar".
                mouse.release(Button.left)


        # Verifica se a distância entre os dedos
        # é menor ou igual a 40 pixels.
        # Nesse caso, considera que o gesto de pinça está fechado.
        if distance <= 40:

            # Verifica se o gesto de pinça ainda não foi ativado.
            if pinch == False:

                # Altera o estado da pinça para ativado.
                # Isso evita pressionar o botão repetidamente
                # enquanto os dedos permanecerem próximos.
                pinch = True

                # Pressiona o botão esquerdo do mouse.
                # press() significa "pressionar".
                # O botão permanecerá pressionado até ser liberado.
                mouse.press(Button.left)


# Cria uma função para desenhar os pontos e conexões das mãos.
# image = imagem na qual os pontos serão desenhados.
# hand_landmarks = pontos das mãos encontradas.
def draw_hand_landmarks(image,hand_landmarks):

    # Verifica se alguma mão foi encontrada.
    if hand_landmarks:

        # Percorre todas as mãos detectadas pelo MediaPipe.
        for landmarks in hand_landmarks:

            # Desenha os 21 pontos da mão e suas conexões.
            # HAND_CONNECTIONS define quais pontos serão conectados.
            mp_drawing.draw_landmarks(image,landmarks,mp_hands.HAND_CONNECTIONS)


# Repete o programa continuamente até mandarmos parar.
while True:

    # Captura uma imagem da câmera.
    # success = indica se a captura funcionou (True ou False).
    # image = armazena a imagem capturada.
    success, image = cap.read()


    # Verifica se houve uma falha na captura da imagem.
    if not success:

        # Mostra uma mensagem de erro no terminal.
        print("Não foi possível capturar a imagem da câmera.")

        # Encerra o laço de repetição.
        break


    # Espelha horizontalmente a imagem capturada.
    # 1 = inversão horizontal, como se fosse um espelho.
    image = cv2.flip(image, 1)


    # Converte a imagem do formato BGR para RGB.
    # O OpenCV utiliza BGR por padrão.
    # O MediaPipe espera receber a imagem no formato RGB.
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)


    # Desabilita temporariamente a modificação dos valores da imagem.
    # Isso pode ajudar a otimizar o processamento do MediaPipe,
    # evitando cópias desnecessárias do array.
    image_rgb.flags.writeable = False

    # Envia a imagem para o MediaPipe detectar e rastrear mãos.
    # results armazena os resultados obtidos durante a análise.
    results = hands.process(image_rgb)

    # Permite novamente que os valores da imagem sejam modificados.
    image_rgb.flags.writeable = True


    # Guarda os pontos de referência das mãos encontradas.
    # Cada mão detectada possui 21 pontos.
    hand_landmarks = results.multi_hand_landmarks


    # Chama a função responsável por desenhar
    # os pontos e conexões das mãos sobre a imagem.
    draw_hand_landmarks(image,hand_landmarks)

    # Chama a função responsável por analisar os dedos,
    # movimentar o cursor e controlar o botão esquerdo do mouse.
    count_fingers(image,hand_landmarks)


    # Exibe a imagem em uma janela chamada "Controlador de midia".
    cv2.imshow("Controlador de midia", image)


    # Aguarda aproximadamente 1 milissegundo
    # e verifica se alguma tecla foi pressionada.
    # & = operador AND bit a bit.
    # 0xFF = número 255 em hexadecimal.
    # A operação mantém apenas os 8 bits menos significativos.
    key = cv2.waitKey(1) & 0xFF


    # Verifica se a tecla Esc foi pressionada.
    # 27 = código correspondente à tecla Esc.
    if key == 27: #27 --> Tecla "Esc"

        # Encerra o laço de repetição.
        break


# Encerra o detector de mãos do MediaPipe.
hands.close()

# Desliga e libera a câmera.
cap.release()

# Fecha todas as janelas abertas pelo OpenCV.
cv2.destroyAllWindows()