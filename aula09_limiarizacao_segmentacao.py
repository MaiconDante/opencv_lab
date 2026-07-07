import cv2

img = cv2.imread("images/image02.jpg", 0)

_, th = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
_, th_inv = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY_INV)
th = cv2.adaptiveThreshold(
    img,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    11,
    2
)

cv2.imshow("Original", img)
cv2.imshow("Threshold", th)
cv2.imshow("Threshold Inv", th_inv)
cv2.imshow("Adaptive Threshold", th)


cv2.waitKey(0)
cv2.destroyAllWindows()
