import cv2

image = cv2.imread('image.jpeg')
alpha = 0
beta=2
filter_image = cv2.convertScaleAbs(image,alpha,beta)

cv2.imshow("orignal" , image)
cv2.imshow("Brightness & Contrast" , filter_image)

cv2.waitKey(0)
cv2.destroyAllWindows()