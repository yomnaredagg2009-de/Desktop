import cv2 
from skimage.restoration import denoise_tv_chambolle

img = cv2.imread('image.jpeg', 0)

lambda_reg = 0.9
tv_image = denoise_tv_chambolle(img , weight=lambda_reg)

cv2.imshow("original ", img)
cv2.imshow("tv_denoised_image ", tv_image)
cv2.waitKey(0)
cv2.destroyAllWindows()