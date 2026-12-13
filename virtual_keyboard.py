# Importa o OpenCV, que permite usar a câmera e trabalhar com imagens.
import cv2

# Importa o MediaPipe, que permite detectar e rastrear os pontos das mãos.
# "mp" é um apelido para escrever menos.
import mediapipe as mp

# Importa ferramentas da biblioteca pynput para controlar o teclado.
# Key = permite acessar teclas especiais, como Espaço e as setas.
# KeyCode = permite representar teclas correspondentes a caracteres.
# Controller = permite simular o pressionamento de teclas.
from pynput.keyboard import Key,KeyCode,Controller


# Cria um objeto responsável por controlar o teclado virtualmente.
keyboard = Controller()

# Liga a câmera de número 0 (normalmente a webcam principal).
cap = cv2.VideoCapture(0)


# Obtém a largura das imagens capturadas pela câmera.
# CAP_PROP_FRAME_WIDTH = propriedade da largura do frame.
# int() converte o valor retornado para um número inteiro.
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))

# Obtém a altura das imagens capturadas pela câmera.
# CAP_PROP_FRAME_HEIGHT = propriedade da altura do frame.
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))


# Acessa a ferramenta do MediaPipe responsável pela detecção de mãos.
mp_hands = mp.solutions.hands

# Acessa a ferramenta responsável por desenhar pontos e linhas nas mãos.
mp_drawing = mp.solutions.drawing_utils


# Configura o detector de mãos.
# min_detection_confidence = confiança mínima de 80% para detectar uma mão.
# min_tracking_confidence = confiança mínima de 50% para rastrear a mão.
hands = mp_hands.Hands(min_detection_confidence=0.8,min_tracking_confidence=0.5)


# Guarda os IDs dos pontos das pontas dos cinco dedos.
# 4 = polegar, 8 = indicador, 12 = médio,
# 16 = anelar, 20 = mindinho.
tip_ids = [4,8,12,16,20]


# Cria uma variável para armazenar o estado do controlador de mídia.
# State significa "estado".
# None indica que ainda não foi definido nenhum estado.
state = None


# Cria uma função para contar os dedos levantados
# e executar comandos de reprodução de mídia.
# image = imagem capturada pela câmera.
# hand_landmarks = pontos das mãos encontradas.
# hand_no = índice da mão que será analisada.
# O valor padrão 0 representa a primeira mão detectada.
def count_fingers(image,hand_landmarks,hand_no=0):

    # Permite acessar e modificar a variável state
    # que foi criada fora da função.
    global state


    # Verifica se nenhuma mão foi encontrada.
    if not hand_landmarks:

        # Encerra a função e retorna o valor 0.
        return 0


    # Pega os 21 pontos de referência da mão escolhida.
    landmarks = hand_landmarks[hand_no].landmark

    # Cria uma lista vazia para armazenar o estado dos dedos.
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
        # Portanto, somente quatro dedos serão considerados.
        if lm_index != 4:

            # Verifica se a ponta do dedo está acima da articulação.
            # Nas imagens, o eixo Y aumenta de cima para baixo.
            # Um valor menor de Y indica uma posição mais alta.
            if finger_tip_y < finger_bottom_y:

                # Adiciona 1 à lista, indicando dedo aberto.
                fingers.append(1)

            # Executa este bloco caso a condição anterior seja falsa.
            else:

                # Adiciona 0 à lista, indicando dedo fechado.
                fingers.append(0)


    # Conta quantas vezes o número 1 aparece na lista fingers.
    # O resultado representa a quantidade de dedos levantados,
    # desconsiderando o polegar.
    total_fingers = fingers.count(1)


    # Verifica se os quatro dedos analisados estão levantados.
    if total_fingers == 4:

        # Altera o estado do controlador para "Play".
        # Play significa "reproduzir".
        # Essa instrução apenas altera o estado interno do programa.
        state = "Play"


    # Verifica se todos os quatro dedos estão fechados
    # e se o estado anterior era "Play".
    # O operador and exige que ambas as condições sejam verdadeiras.
    if total_fingers == 0 and state == "Play":

        # Altera o estado do controlador para "Pause".
        # Isso evita que o mesmo comando seja executado
        # continuamente enquanto os dedos permanecerem fechados.
        state = "Pause"

        # Simularia o pressionamento da tecla Espaço (está desativado).
        #keyboard.press(Key.space)

        # Simula o pressionamento da tecla K.
        # KeyCode.from_char() transforma um caractere
        # em uma representação de tecla.
        # No YouTube, a tecla K alterna entre reprodução e pausa.
        keyboard.press(KeyCode.from_char("k"))

        # Simula a liberação da tecla K.
        # release() significa "liberar" ou "soltar".
        keyboard.release(KeyCode.from_char("k"))


    # Obtém a posição horizontal da ponta do dedo indicador.
    # O ID 8 representa a ponta do indicador.
    # O MediaPipe fornece uma coordenada normalizada.
    # Multiplica essa coordenada pela largura da imagem
    # para obter a posição horizontal em pixels.
    finger_tip_x = (landmarks[8].x)*width


    # Verifica se apenas um dos quatro dedos está levantado.
    if total_fingers == 1:

        # Verifica se a ponta do indicador está na região
        # esquerda delimitada pelo valor width - 450.
        if finger_tip_x < width - 450:

            # Mostra no terminal qual comando será executado.
            print("Reproduzir para trás")

            # Simula o pressionamento da tecla de seta para a esquerda.
            # Em determinados reprodutores, essa tecla retrocede o vídeo.
            keyboard.press(Key.left)


        # Verifica se a ponta do indicador está na região
        # direita delimitada pelo valor width - 150.
        if finger_tip_x > width - 150:

            # Mostra no terminal qual comando será executado.
            print("Reproduzir para frente")

            # Simula o pressionamento da tecla de seta para a direita.
            # Em determinados reprodutores, essa tecla avança o vídeo.
            keyboard.press(Key.right)


    # Retornaria a quantidade de dedos levantados (está desativado).
    #return total_fingers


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


    # Desabilita temporariamente a possibilidade de modificar
    # os valores do array que representa a imagem.
    # Isso pode ajudar a otimizar o processamento do MediaPipe,
    # evitando cópias desnecessárias da imagem.
    image_rgb.flags.writeable = False

    # Envia a imagem para o MediaPipe detectar e rastrear mãos.
    # results armazena os resultados obtidos durante a análise.
    results = hands.process(image_rgb)

    # Permite novamente que os valores da imagem sejam modificados.
    image_rgb.flags.writeable = True


    # Guarda os pontos de referência das mãos encontradas.
    # Cada mão detectada possui 21 pontos.
    hand_landmarks = results.multi_hand_landmarks


    # Verifica se alguma mão foi encontrada.
    if hand_landmarks:

        # Mostra no terminal a quantidade de mãos detectadas.
        # len() retorna a quantidade de elementos encontrados.
        # A f-string permite inserir o resultado dentro do texto.
        print(f"Mãos detectadas: {len(hand_landmarks)}")


        # Chama a função responsável por desenhar
        # os pontos e conexões das mãos sobre a imagem.
        draw_hand_landmarks(image, hand_landmarks)


        # Chama a função responsável por contar os dedos
        # e executar os comandos de controle de mídia.
        # Como hand_no não foi informado, analisa a primeira mão.
        # Atualmente, a função retorna None quando encontra uma mão,
        # pois a instrução return total_fingers está desativada.
        total_fingers = count_fingers(image, hand_landmarks)


    # Executa este bloco caso nenhuma mão seja encontrada.
    else:

        # Mostra uma mensagem informando que nenhuma mão foi detectada.
        print("Nenhuma mão detectada.")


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