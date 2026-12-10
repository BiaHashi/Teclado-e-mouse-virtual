# Teclado e Mouse Virtuais

![Status-Concluído](https://img.shields.io/badge/Status-Concluído-brightgreen?style=for-the-badge&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

Projeto desenvolvido em Python utilizando as bibliotecas OpenCV, MediaPipe, Pynput e PyAutoGUI para controlar funções do teclado e do mouse por meio de gestos realizados com as mãos, capturados em tempo real pela webcam.

---
## 📚 Aprendizados
- Utilização das bibliotecas OpenCV e MediaPipe para visão computacional.
- Captura e processamento de imagens pela webcam.
- Detecção e rastreamento de mãos em tempo real.
- Identificação dos pontos de referência das mãos (landmarks).
- Reconhecimento de gestos por meio da posição dos dedos.
- Utilização da biblioteca Pynput para simular comandos do teclado e do mouse.
- Utilização da biblioteca PyAutoGUI para identificar as dimensões da tela do computador.
- Aplicação de cálculos matemáticos para determinar a distância entre os dedos.
- Conversão das coordenadas da webcam para as coordenadas da tela do computador.
- Utilização de funções, listas, variáveis globais, estruturas de repetição e condicionais.
- Configuração e execução dos códigos no Visual Studio Code.

## ⚙️ Funcionalidades
### Teclado Virtual

- Captura de vídeo em tempo real pela webcam.
- Detecção e rastreamento dos movimentos das mãos.
- Identificação da quantidade de dedos levantados, desconsiderando o polegar.
- Controle da reprodução de vídeos por meio de gestos.
- Alternância entre reprodução e pausa utilizando o comando da tecla K ao fechar a mão após levantar quatro dedos.
- Retrocesso da reprodução utilizando a seta esquerda.
- Avanço da reprodução utilizando a seta direita.
- Exibição dos pontos de referência e das conexões das mãos.
- Encerramento do programa ao pressionar a tecla Esc.Funcionalidade 2

### Mouse Virtual
- Captura de vídeo em tempo real pela webcam.
- Detecção e rastreamento dos movimentos das mãos.
- Identificação das pontas dos dedos indicador e polegar.
- Cálculo da distância e do ponto central entre os dois dedos.
- Movimentação do cursor do mouse por meio dos movimentos da mão.
- Acionamento do botão esquerdo do mouse ao aproximar os dedos indicador e polegar.
- Liberação do botão esquerdo do mouse ao afastar os dedos.
- Possibilidade de selecionar e arrastar elementos utilizando gestos.
- Exibição de uma linha conectando as pontas dos dedos.
- Encerramento do programa ao pressionar a tecla Esc.

## 🛠️ Stack
Tecnologias e ferramentas utilizadas:

- Python
- OpenCV (cv2)
- MediaPipe
- Pynput
- PyAutoGUI
- Math (biblioteca matemática nativa do Python)
- Visual Studio Code

## 🚀 Deploy
1. Clone ou baixe este repositório.

```bash
git clone https://github.com/BiaHashi/Teclado-e-mouse-virtual
```

2. Abra os arquivos ".py" e execute-os pelo VS Code para ver o resultado

## ✅ Licença
- **Permissão de Uso:** O código pode ser usado somente para fins educacionais.

- **Modificação e Distribuição:** Qualquer pessoa pode modificar o código e redistribuí-lo, seja na forma original ou modificada, desde que citando autores.

- **Inclusão da Licença:** Ao redistribuir o software, a licença original e o aviso de direitos autorais devem ser incluídos no código fonte ou na documentação, garantindo que futuros usuários conheçam seus direitos.

- **Isenção de Garantia:** O software é fornecido "como está", sem garantias de qualquer tipo, explícitas ou implícitas. Os autores não são responsáveis por quaisquer danos decorrentes do uso do software.

## 👩🏻‍💻 Autor(es)
- [@BiaHashii](https://github.com/BiaHashi)
