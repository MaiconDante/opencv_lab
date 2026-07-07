import cv2
import matplotlib.pyplot as plt

# Carregando a imagem em escala de cinza
img = cv2.imread("images/image03.jpg", 0)

# Histograma da imagem
hist = cv2.calcHist([img], [0], None, [256], [0, 256])

# Carregando a imagem em escala de cinza
img1 = cv2.imread("images/image03.jpg", 0)

# Histograma da segunda imagem
hist1 = cv2.calcHist([img1], [0], None, [256], [0, 256])

# Exibindo os primeiros 10 valores do histograma
print(hist[:10])
print(hist1[:10])

# Gerando o gráfico do histograma
plt.plot(hist)
plt.title("Histograma da Imagem")
plt.show()

# Gerando o gráfico do histograma da segunda imagem
plt.plot(hist1)
plt.title("Histograma da Imagem")
plt.show()
