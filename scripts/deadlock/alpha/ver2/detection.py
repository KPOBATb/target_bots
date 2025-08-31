from ultralytics import YOLO
import torch
import torchvision

import datetime
from PIL import ImageGrab

model = YOLO("C:\\python\\target_bots\\models\\yolo11l_deadlock.pt")



def take_screenshot():
    screenshot = ImageGrab.grab()
    # timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    # filename = f"screenshot_{timestamp}.png"
    # screenshot.save(filename)
    return screenshot

def enemy_detection(img):
    result = model.predict(
        img,
        save=False,
        device=0)

    enemy_index=torch.where(result[0].boxes.cls==1.0)
    try:
        enemy_location=result[0].boxes.xyxy[0]
    except:
        enemy_location = None
    return enemy_location
