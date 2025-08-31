from ultralytics import YOLO
import torch
import torchvision
from pynput import mouse, keyboard
import pyautogui
import time
import os
from PIL import ImageGrab
import datetime
import pydirectinput
import keyboard as kb
import time
import matplotlib.pyplot as plt
from PIL import Image
import numpy as np


model = YOLO("C:\\python\\target_bots\\models\\yolo11l_deadlock.pt")

last_button = None
path_to_screen = None

def take_screenshot():
    global path_to_screen
    os.makedirs("imgs/", exist_ok=True)
    screenshot = ImageGrab.grab()
    
    width, height = screenshot.size

    square_size = min(width, height)

    left = (width - square_size) // 2
    top = (height - square_size) // 2
    right = left + square_size
    bottom = top + square_size

    # = screenshot.crop((left, top, right, bottom))
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"imgs/screenshot_{timestamp}.png"
    screenshot.save(filename)
    print(f"Скриншот сохранен: {filename}")
    path_to_screen = filename
    return filename

def detection_enemy():
    result = model.predict(
        path_to_screen,
        save=False,
        device="cpu")

    enemy_index = torch.where(result[0].boxes.cls == 1.0)
    enemy_location = result[0].boxes.xyxy[0]
    return enemy_location

def visualize_detection(image_path, target_coords):
    # Загрузка изображения
    img = Image.open(image_path)
    img_array = np.array(img)

    # Получаем размеры изображения
    height, width = img_array.shape[:2]

    # Центр экрана
    center_x, center_y = width // 2, height // 2

    # Координаты цели
    x1, y1 = target_coords

    # Создаем figure и axes
    fig, ax = plt.subplots(1, 1, figsize=(12, 8))

    # Отображаем изображение
    ax.imshow(img_array)

    # Рисуем линию от центра к целевой точке
    ax.plot([center_x, x1], [center_y, y1], 'g-', linewidth=2, alpha=0.8)

    # Рисуем точки
    ax.plot(center_x, center_y, 'ro', markersize=8, label=f'Center ({center_x},{center_y})')
    ax.plot(x1, y1, 'bo', markersize=8, label=f'Target ({int(x1)},{int(y1)})')

    # Добавляем информацию о смещении
    offset_x = x1 - center_x
    offset_y = y1 - center_y
    ax.text(center_x + 50, center_y - 50, 
            f'Offset: X={int(offset_x)}, Y={int(offset_y)}', 
            bbox=dict(facecolor='yellow', alpha=0.7))

    # Добавляем легенду
    ax.legend(loc='best')
    ax.axis('off')
    ax.set_title('Target Detection Visualization')

    # Показываем изображение
    plt.tight_layout()
    plt.show()

print("Слушаем боковые кнопки мыши...")
print("Нажмите L для скриншота и обнаружения. Нажмите Ctrl+C для выхода")

try:
    while True:
        kb.wait("l")
        
        # Делаем скриншот
        image_path = take_screenshot()
        print('-------')
        
        # Загружаем изображение для получения размеров
        img = Image.open(path_to_screen)
        img_array = np.array(img)
        height, width = img_array.shape[:2]
        center_x, center_y = width // 2, height // 2

        print("start detection")
        start_time = datetime.datetime.now()

        xy = detection_enemy()

        end_time = datetime.datetime.now()

        print(f"end detection - {end_time - start_time}")

        target_x = (xy[0] + xy[2]) / 2
        target_y = (xy[1] + xy[3]) / 2

        move_x = target_x - center_x
        move_y = target_y - center_y
        
        sensitivity = 6
        move_x_rel = int(move_x * sensitivity*1.1)
        move_y_rel = int(move_y * sensitivity*1.1)

        pydirectinput.moveRel(move_x_rel, move_y_rel, relative=True)

        print(f"Координаты цели: {xy}")
        print(f"Центр цели: ({target_x:.1f}, {target_y:.1f})")
        print(f"Смещение от центра: X={move_x:.1f}, Y={move_y:.1f}")
        print(f"Движение мыши: X={move_x_rel}, Y={move_y_rel}")

        # visualize_detection(image_path, (target_x, target_y))
        
        print("\nНажмите L для следующего скриншота или Ctrl+C для выхода")

except KeyboardInterrupt:
    print("Выход из программы")