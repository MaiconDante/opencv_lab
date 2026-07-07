import cv2

# Carregando a imagem
img = cv2.imread("images/image01.jpg")

# Redimensionando a imagem
nova = cv2.resize(img, (400, 300))

# Exibindo a imagem original e a redimensionada
cv2.imshow("Original", img)
cv2.imshow("Redimensionada", nova)

cv2.waitKey(0)
cv2.destroyAllWindows()


# Manter a proporção da imagem ao redimensionar
proporcao = cv2.resize(img, None, fx=0.5, fy=0.5)

# Exibindo a imagem redimensionada mantendo a proporção
cv2.imshow("Proporcional", proporcao)
cv2.waitKey(0)
cv2.destroyAllWindows()


import numpy as np

# Movendo a imagem
altura, largura = img.shape[:2]

# Definindo a matriz de transformação para mover a imagem
M = np.float32([[1, 0, 100],
                [0, 1, 50]])

# Aplicando a transformação de movimento à imagem
movida = cv2.warpAffine(img, M, (largura, altura))

# Exibindo a imagem movida
cv2.imshow("Movida", movida)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Rotacionando a imagem
centro = (largura // 2, altura // 2)

# Definindo a matriz de transformação para rotacionar a imagem em 45 graus
M = cv2.getRotationMatrix2D(centro, 45, 1)

# Aplicando a transformação de rotação à imagem
rotacionada = cv2.warpAffine(img, M, (largura, altura))

# Exibindo a imagem rotacionada
cv2.imshow("Rotacionada", rotacionada)
cv2.waitKey(0)
cv2.destroyAllWindows() 
