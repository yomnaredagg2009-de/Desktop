import cv2
import imutils
import numpy as np
from skimage.restoration import denoise_tv_chambolle
from skimage.feature import local_binary_pattern
import scipy.io.wavfile as wavfile 
from scipy.signal import wiener
import matplotlib.pyplot as plt
from skimage.feature import local_binary_pattern



image = cv2.imread("image.jpeg")

# Rotation
rotated = imutils.rotate(image, 180)

# Get image dimensions
h, w = image.shape[:2]

# Translation
t_x = 100
t_y = 50

matrix_tran = np.float32([
    [1, 0, t_x],
    [0, 1, t_y]
])

tran = cv2.warpAffine(image, matrix_tran, (w, h))

# Resize
new_h = int(h * 0.5)
new_w = int(w * 0.5)

resize = cv2.resize(image, (new_w, new_h))

# Medium Filter
medium = cv2.medianBlur(image, ksize=5)

# RLE Encoding
def rle_encoding(data):
    prev_pixel = ''
    encoding = ''
    count = 1

    for pixel in data:
        if pixel != prev_pixel:

            if prev_pixel != '':
                encoding += str(count) + '(' + str(prev_pixel) + ')'
                count = 1

            prev_pixel = pixel

        else:
            count += 1

    encoding += str(count) + '(' + str(prev_pixel) + ')'

    return encoding


# Grayscale
gray = cv2.imread("image.jpeg", cv2.IMREAD_GRAYSCALE)

# RLE
data = gray.flatten()
encodingdata = rle_encoding(data)

# Brightness
alpha = 1
beta = 50

bright = cv2.convertScaleAbs(
    image,
    alpha=alpha,
    beta=beta
)

# 8 bit -> 24 bit
image_RGB = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

image_RGB[:, :, 0] = 0
image_RGB[:, :, 1] = 0

# TV
wigh = 0.9
tv = denoise_tv_chambolle(gray,weight=wigh )


# winner 
fs, noisy_signal = wavfile.read('noisy_audio.wav')
noisy_signal= noisy_signal/ np.max(np.abs(noisy_signal))

filtred_signal = wiener(noisy_signal,noise = 1e-1)

filtred_signal = (filtred_signal*32767).astype(np.int16)
wavfile.write("filter.wav",fs,filtred_signal)

# LBP 

lbp = local_binary_pattern(gray,8,1,method='uniform')

plt.subplot(131)
plt.imshow(gray,cmap='gray')
plt.title("Orignal")

plt.subplot(132)
plt.imshow(lbp,cmap='gray')
plt.title("LBP")

plt.subplot(133)
plt.hist(lbp.ravel(),bins=range(11))
plt.title("Horg")


# Display
cv2.imshow("Original", image)
cv2.imshow("Rotate", rotated)
cv2.imshow("Translation", tran)
cv2.imshow("Resize", resize)
cv2.imshow("Medium Filter", medium)
cv2.imshow("Brightness", bright)
cv2.imshow("24 bit -> 8 bit", gray)
cv2.imshow("8-bit -> 24-bit", image_RGB)
cv2.imshow("denoise_tv_chambolle", tv)
plt.show()
wavfile.write("Filtred",fs,filtred_signal)
print("Encoding", encodingdata)

cv2.waitKey(0)
cv2.destroyAllWindows()