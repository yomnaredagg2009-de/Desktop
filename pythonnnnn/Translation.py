import cv2
import numpy as np

image = cv2.imread('image.jpeg')
cols , rows = image.shape[:2]


t_x = 100
t_y = 50

matrix_tran = np.float32([[1,0,t_x] , [0,1,t_y]])

translated_image = cv2.warpAffine(image,matrix_tran,(cols,rows))

cv2.imshow("Original Image", image)
cv2.imshow("Translated Image", translated_image)

cv2.waitKey(0)
cv2.destroyAllWindows()

