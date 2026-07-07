import cv2

img = cv2.imread("images/image01.jpg", 0)       

blur = cv2.GaussianBlur(img, (5,5), 0)
edges = cv2.Canny(blur, 50, 100)

cv2.imshow("Original", img)
cv2.imshow("Edges", edges)

cv2.waitKey(0)
cv2.destroyAllWindows()
