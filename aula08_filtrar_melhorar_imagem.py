import cv2

img = cv2.imread("images/image03.jpg.jpg")

blur = cv2.blur(img, (5, 5))
gauss = cv2.GaussianBlur(img, (5, 5), 0)
median = cv2.medianBlur(img, 5)

cv2.imshow("Original", img)
cv2.imshow("Blur", blur)
cv2.imshow("Gauss", gauss)
cv2.imshow("Median", median)

cv2.waitKey(0)
cv2.destroyAllWindows()
