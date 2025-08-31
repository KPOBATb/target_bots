import cv2
import numpy as np

img = "ver6/Screenshot 2025-08-28 225411.png"

def detect_red_color(image_path):
    # Загрузка изображения
    image = cv2.imread(image_path)
    
    # Конвертация в HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    
    # Определение диапазонов красного
    lower_red1 = np.array([0, 50, 50])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([170, 50, 50])
    upper_red2 = np.array([180, 255, 255])
    
    # Создание масок
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    red_mask = cv2.bitwise_or(mask1, mask2)
    
    # Улучшение маски
    kernel = np.ones((5,5), np.uint8)
    red_mask = cv2.morphologyEx(red_mask, cv2.MORPH_CLOSE, kernel)
    red_mask = cv2.morphologyEx(red_mask, cv2.MORPH_OPEN, kernel)
    
    # Применение маски
    red_only = cv2.bitwise_and(image, image, mask=red_mask)
    
    return red_only

def find_red_pixels_fast(image):
    """
    Быстро находит красные пиксели используя векторизованные операции NumPy
    Возвращает маску и координаты красных пикселей
    """
    # Конвертация в numpy array для быстрых операций
    if isinstance(image, str):
        img = cv2.imread(image)
    else:
        img = image.copy()
    
    # Разделение каналов
    b, g, r = cv2.split(img)
    
    # Быстрый критерий для красного: R > G и R > B
    red_mask = (g > 240) & (b > 240) & (r > 200)

    # Получение координат красных пикселей
    y_coords, x_coords = np.where(red_mask)
    red_coordinates = list(zip(x_coords, y_coords))
    
    return red_mask.astype(np.uint8) * 255, red_coordinates

# Использование
mask, coords = find_red_pixels_fast('ver6/Screenshot 2025-08-28 225411.png')
print(f"Найдено {len(coords)} красных пикселей")
print(coords)
# Использование

red_detected = detect_red_color(img)

# Сохранение результата
cv2.imwrite('red_detected.jpg', red_detected)
