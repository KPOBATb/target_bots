from ultralytics import YOLO
import torch
import torchvision

from pynput import mouse,keyboard



import pyautogui
import time

import os
from PIL import ImageGrab
import datetime

import pydirectinput
import keyboard
import time

import matplotlib.pyplot as plt
from PIL import Image
import numpy as np

model = YOLO("C:\\python\\target_bots\\models\\yolo11l_deadlock.pt")

last_button = None

def on_click(x, y, button, pressed):
    global last_button
    if pressed:
        if button == mouse.Button.x1:
            last_button = "x1"
        elif button == mouse.Button.x2:
            last_button = "x2"

print("Слушаем боковые кнопки мыши...")
print("Нажмите Ctrl+C для выхода")

# listener = mouse.Listener(on_click=on_click)
# listener.start()


path_to_screen = None
def take_screenshot():
    global path_to_screen
    os.makedirs("imgs/", exist_ok=True)
    screenshot = ImageGrab.grab()
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"imgs/screenshot_{timestamp}.png"
    screenshot.save(filename)
    print(f"Скриншот сохранен: {filename}")
    path_to_screen = filename

def detection_enemy():
    result = model.predict(
    path_to_screen,
    save=False,
    device=0)

    enemy_index=torch.where(result[0].boxes.cls==1.0)
    enemy_location=result[0].boxes.xyxy[0]
    return enemy_location 




print("Нажмите L для скриншота. Нажмите Ctrl+C для выхода")


try:
    keyboard.wait("l")
    take_screenshot()
    print('-------')
    img = Image.open(path_to_screen)
    img_array = np.array(img)
    height, width = img_array.shape[:2]
    center_x, center_y = width // 2, height // 2

    xy=detection_enemy().tolist()
    
    x=(xy[0]+xy[2])/2
    y=(xy[1]+xy[3])/2

    x=abs(int(x)-center_x)*5
    y=abs(int(y)-center_y)*5

    pydirectinput.moveRel(x,y,relative=True)

    print(xy)
    print(x,y)
    print(abs(int(x)-center_x),abs(int(y)-center_y))
except KeyboardInterrupt:
    print("Выход из программы")