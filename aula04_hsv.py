import cv2

img = cv2.imread("images/image01.jpg")

# Convertendo a imagem de BGR para HSV
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

h, s, v = cv2.split(hsv)

cv2.imshow("Hue", h)
cv2.imshow("Saturation", s)
cv2.imshow("Value", v)

cv2.waitKey(0)
cv2.destroyAllWindows()

import numpy as np

# Definindo os limites inferior e superior para a cor verde em HSV
lower_green = np.array([40, 50, 50])
upper_green = np.array([80, 255, 255])

# Criando uma máscara para a cor verde
mask = cv2.inRange(hsv, lower_green, upper_green)
# Aplicando a máscara na imagem original
result = cv2.bitwise_and(img, img, mask=mask)

# Mostrando as imagens
cv2.imshow("Original", img)
cv2.imshow("Mask", mask)
cv2.imshow("Resultado", result)

cv2.waitKey(0)
cv2.destroyAllWindows()
