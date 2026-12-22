import cv2

image = cv2.imread('medium_filter.jpeg')

filter_image = cv2.medianBlur(image,ksize=5)

cv2.imshow("orignal" , image)
cv2.imshow("medium filter" , filter_image)

cv2.waitKey(0)
cv2.destroyAllWindows()