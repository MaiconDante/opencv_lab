import cv2
import numpy as np

print(cv2.__version__)
print(np.__version__)

# Aula 01 - cv2.imread() - Carregar uma imagem do disco para a memória como uma matriz numpy
image = cv2.imread("images/image01.jpg")

if image is None:
    print("Erro: Imagem não encontrada !")
else:
    print("Imagem carregada com sucesso !")
    # Display image information - Significa que a imagem foi carregada corretamente como matriz numpy
    print(type(image))
    # Display image shape - Significa (altura, largura, canais) - 1830 pixels de altura 2728 pixels de largura 3 canais de cor
    print(image.shape)
    # Display image data type - Significa Unsigned Integer 8 bits
    print(image.dtype)
    # Display image size - Significa 1830 * 2728 * 3 = 14968800 pixels
    print(image.size)

    # Aula 01 - cv2.imshow() - Exibir a imagem em uma janela
    # Display image - Exibir a imagem em uma janela chamada "Fotos de 3 Pessoas"
    cv2.imshow("Fotos de 3 Pessoas", image)
    # Wait for a key press indefinitely or for a specified amount of time in milliseconds
    cv2.waitKey(5000)  # Wait for 5000 milliseconds (5 seconds)
    # Destroy all windows created by OpenCV
    cv2.destroyAllWindows()
