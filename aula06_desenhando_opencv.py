import cv2
import numpy as np

# Carregando a imagem
img = cv2.imread("images/image04.jpg")

# Desenhando uma linha na imagem
cv2.line(img, (50, 50), (300, 300), (0, 255, 0), 2)

# Desenhando um retângulo na imagem
cv2.rectangle(img, (100, 100), (400, 400), (255, 0, 0), 3)

# Desenhando um círculo na imagem
cv2.circle(img, (250, 250), 100, (0, 0, 255), -1)

# Desenhando um polígono na imagem
pts = np.array([[200, 50], [300, 100], [250, 200], [150, 200], [100, 100]], np.int32)
pts = pts.reshape((-1, 1, 2))
cv2.polylines(img, [pts], True, (255, 255, 0), 2)

# Desenhando texto na imagem
cv2.putText(img, "OpenCV", (50, 450), cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 3)  

# Exibindo a imagem com as formas desenhadas
cv2.imshow("Linha", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
