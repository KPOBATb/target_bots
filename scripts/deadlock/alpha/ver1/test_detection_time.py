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


path_to_screen="imgs/screenshot_20250821_202449.png"

print("start detection")
start_time = datetime.datetime.now()

result = model.predict(
path_to_screen,
save=True,
device=0)


enemy_index=torch.where(result[0].boxes.cls==1.0)
enemy_location=result[0].boxes.xyxy[0]
 

end_time = datetime.datetime.now()
print(f"end detection - {end_time - start_time}")