import cv2
import numpy as np

# Загрузка изображения (предполагаем, что my_photo уже загружено)
my_photo = cv2.imread("ver6/4hero.png")
my_photo = cv2.cvtColor(my_photo, cv2.COLOR_BGR2HSV)


h_channel = my_photo[:,:,0]
s_channel = my_photo[:,:,1]
v_channel = my_photo[:,:,2]
bin_img = np.zeros(my_photo.shape)

# Преобразование HSL(15, 3%, 27%) в HSV для OpenCV
# OpenCV: H = 0-180, S = 0-255, V = 0-255
# HSL: H = 0-360, S = 0-100%, V = 0-100%

# Целевой цвет HSL(15, 3%, 27%)
target_h_hsl = 15
target_s_hsl = 3
target_v_hsl = 27

# Преобразование в OpenCV HSV
target_h = int(target_h_hsl / 2)        # 15° -> 7.5 -> 7
target_s = int(target_s_hsl * 2.55)     # 3% -> 7.65 -> 7
target_v = int(target_v_hsl * 2.55)     # 27% -> 68.85 -> 68

print(f"Цвет HSL(15, 3%, 27%) в OpenCV HSV: H={target_h}, S={target_s}, V={target_v}")

# Допуски (можно настроить)
h_tolerance = 5    # ±5 в OpenCV (±10° в HSL)
s_tolerance = 10   # ±10 в OpenCV (±4% в HSL)
v_tolerance = 15   # ±15 в OpenCV (±6% в HSL)

# Поиск первого цвета (красные оттенки)
bin_img[(h_channel < 20) * (h_channel > 0) * (v_channel > 100)] = [0, 0, 255]

# Поиск второго цвета HSL(15, 3%, 27%)
mask_color2 = (
    (h_channel >= target_h - h_tolerance) * 
    (h_channel <= target_h + h_tolerance) *
    (s_channel >= target_s - s_tolerance) *
    (s_channel <= target_s + s_tolerance) *
    (v_channel >= target_v - v_tolerance) *
    (v_channel <= target_v + v_tolerance)
)

bin_img[mask_color2] = [0, 255, 0]  # Зеленый для второго цвета

# Альтернативный вариант с более широкими допусками
mask_color2_wide = (
    (h_channel >= 5) * (h_channel <= 10) *  # H: 5-10 (10-20° в HSL)
    (s_channel >= 0) * (s_channel <= 15) *  # S: 0-15 (0-6% в HSL)
    (v_channel >= 60) * (v_channel <= 80)   # V: 60-80 (24-31% в HSL)
)

bin_img[mask_color2_wide] = [255, 0, 0]  # Синий для широкого диапазона

# Показать результаты
cv2.imshow('Original', cv2.cvtColor(my_photo, cv2.COLOR_HSV2BGR))
cv2.imshow('Binary Result', bin_img)

# Создать изображение только с найденными цветами
result_only = cv2.bitwise_and(
    cv2.cvtColor(my_photo, cv2.COLOR_HSV2BGR), 
    cv2.cvtColor(my_photo, cv2.COLOR_HSV2BGR), 
    mask=cv2.cvtColor(bin_img.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.uint8)
)

cv2.imshow('Colors Only', result_only)

print("Легенда:")
print("Красный: исходный диапазон (H:0-20, V>100)")
print("Зеленый: HSL(15,3%,27%) с допусками")
print("Синий: широкий диапазон вокруг HSL(15,3%,27%)")

cv2.waitKey(0)
cv2.destroyAllWindows()