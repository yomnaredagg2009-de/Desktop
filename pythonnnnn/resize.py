import cv2

image = cv2.imread('medium_filter.jpeg')

(h , w) = image.shape[:2]

new_h = int(h *0.5)

new_w = int(w *0.5)

filter_image = cv2.resize(image,(new_w,new_h))

cv2.imshow("orignal" , image)
cv2.imshow("medium filter" , filter_image)

cv2.waitKey(0)
cv2.destroyAllWindows()