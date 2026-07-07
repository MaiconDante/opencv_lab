import cv2

img = cv2.imread("images/image01.jpg")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
hsv  = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
rgb  = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

cv2.imshow("BGR Original", img)
cv2.imshow("Gray", gray)
cv2.imshow("HSV - Canal H", hsv[:, :, 0])
cv2.imshow("RGB", rgb)

cv2.waitKey(0)
cv2.destroyAllWindows()
