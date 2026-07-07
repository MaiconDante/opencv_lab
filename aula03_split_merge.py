import cv2

# Aula 03 - cv2.cvtColor() - Converter o espaço de cores de uma imagem
image = cv2.imread("images/image04.jpg")

# Desaclopando os canais de cores BGR da imagem
b, g, r = cv2.split(image)  # Separando os canais de cores BGR da imagem

cv2.imshow("Canal Azul", b)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imshow("Canal Verde", g)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imshow("Canal Vermelho", r)
cv2.waitKey(0)
cv2.destroyAllWindows()

# img_reconstruida = cv2.merge((b, g, r)) # Reconstruindo a imagem a partir dos canais de cores BGR
img_reconstruida = cv2.merge((r, g, b))  # Reconstruindo a imagem a partir dos canais de cores RGB (invertendo a ordem dos canais)
cv2.imshow("Imagem Reconstruída", img_reconstruida)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Removendo o canal azul da imagem
zero = b * 0
# img_sem_azul = cv2.merge((zero, g, r))  # Reconstruindo a imagem sem o canal azul
img_sem_azul = cv2.merge((zero, g, r))
cv2.imshow("Imagem Sem Azul", img_sem_azul)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Removendo o canal verde e o canal azul da imagem
img_red = cv2.merge((b*0, g*0, r)) # Criando uma imagem apenas com o canal vermelho
cv2.imshow("Imagem Vermelha", img_red)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Removendo o canal verde e o canal vermelho da imagem
img_blue = cv2.merge((b, g*0, r*0)) # Criando uma imagem apenas com o canal azul
cv2.imshow("Imagem Azul", img_blue)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Removendo o canal azul e o canal vermelho da imagem
img_blue = cv2.merge((b*0, g, r*0)) # Criando uma imagem apenas com o canal verde
cv2.imshow("Imagem Azul", img_blue)
cv2.waitKey(0)
cv2.destroyAllWindows()
