# import cv2
# import matplotlib.pyplot as plt
# from skimage.feature import local_binary_pattern

# img = cv2.imread('image.jpeg', 0)

# lbp = local_binary_pattern(img, 8, 1, method='uniform')

# plt.subplot(131)
# plt.imshow(img, cmap='gray')
# plt.title('Original')

# plt.subplot(132)
# plt.imshow(lbp, cmap='gray')
# plt.title('LBP')

# plt.subplot(133)
# plt.hist(lbp.ravel(), bins=range(11))
# plt.title('Histogram')

# plt.show()












import cv2 
import matplotlib.pyplot as plt
from skimage.feature import local_binary_pattern

img = cv2.imread('image.jpeg', 0)

lbp = local_binary_pattern(img , 8 , 1 , method= "uniform")

plt.subplot(131)
plt.imshow(img ,cmap='gray')
plt.title("Orignal") 

plt.subplot( 132) 
plt.imshow(lbp , 'gray')
plt.title("LBP")

plt.subplot(133)
plt.hist(lbp.ravel() , bins=range(11))
plt.title("Historgam")

plt.show()



