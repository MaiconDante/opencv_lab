import cv2

# Aula 02 - Manipulação de Imagem
image = cv2.imread("images/image02.jpg")

if image is None:
    print("Erro: Imagem não encontrada !")
else:
    print("Imagem carregada com sucesso !")
    # image[100, 200] = [0, 0, 255] # Alterando o pixel na posição (100, 200) para a cor vermelha (BGR: [0, 0, 255])
    
    # [y1:y2, x1:x2] = [B, G, R] - Alterando os pixels na região definida pelos limites y1, y2, x1 e x2 para a cor especificada (BGR)
    # image[50:150, 50:150] = [0, 255, 0] # Alterando o pixel na posição (50:150, 50:150) para a cor verde (BGR: [0, 255, 0])

    # image[0:50, :] = [0, 0, 255] # Alterando os pixels na região definida pelos limites y1, y2, x1 e x2 para a cor vermelha (BGR: [0, 0, 255]) Criando uma faixa vermelha na parte superior da imagem.

    
    image[0:50, :] = [0, 0, 0] # Cria borda preta na parte superior da imagem
    image[-50:, :] = [0, 0, 0] # Cria borda preta na parte inferior da imagem
    image[:, 0:50] = [0, 0, 0] # Cria borda preta na parte esquerda da imagem
    image[:, -50:] = [0, 0, 0] # Cria borda preta na parte direita da imagem

    cv2.imshow("Imagem Alterada", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
