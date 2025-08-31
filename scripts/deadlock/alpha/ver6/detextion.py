import cv2
import numpy as np

# Загрузка изображения
img = cv2.imread("ver6/4hero.png")

img = cv2.medianBlur(img,5)

h_channel = img[:,:,0]
s_channel = img[:,:,1]
v_channel = img[:,:,2]
bin_img = np.zeros(img.shape)
bin_img[(h_channel < 20) * (h_channel > 0) * (v_channel>100)] = [0, 0, 255]

# bin_img2 = np.zeros(img.shape)
# bin_img2[(h_channel < 80) * (h_channel > 60) *(v_channel > 50) ] = [0, 255, 0]


# res = cv2.findContours(, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)

#hsl(15, 3%, 27%)
cv2.imshow('res1',bin_img)
# cv2.imshow('res2',bin_img2)

grey = img[:,:,2]
cv2.imshow('res2',img)
cv2.waitKey(0)
cv2.destroyAllWindows()