from ultralytics import YOLO
import torch
from PIL import ImageGrab
import numpy as np
import cv2 as cv
try:
    import dxcam
    _cam = dxcam.create(output_idx=0)  # основной монитор
except Exception:
    _cam = None

def take_screenshot(region=None):
    # region: (left, top, right, bottom)
    if _cam is not None:
        frame = _cam.grab(region=region)  # np.ndarray (BGR)
        if frame is None:
            # редкий сбой захвата -> fallback
            img = ImageGrab.grab(bbox=region)
            return np.array(img)  # RGB
        return frame[..., ::-1]  # BGR->RGB
    else:
        img = ImageGrab.grab(bbox=region)
        return np.array(img)  # RGB
    

model = YOLO("C:\\python\\target_bots\\models\\yolo11l_deadlock.pt")

@torch.no_grad()
def enemy_detection(img,previous_enemy,center_x,center_y):
    result = model.predict(
        img,
        save=True,
        device=0,
        conf=0.6,  # Добавить порог уверенности
        verbose=True  # Убрать лишний вывод
    )
    
    # Искать всех врагов, а не только первого
    enemy_indices = torch.where(result[0].boxes.cls == 1.0)
    
    if len(enemy_indices[0]) > 0:
        # Выбрать ближайшего врага (самый большой bbox)
        boxes = result[0].boxes.xyxy[enemy_indices]
        areas = (boxes[:, 2] - boxes[:, 0]) * (boxes[:, 3] - boxes[:, 1])
        closest_idx = torch.argmax(areas)
        nearest_enemy = boxes[closest_idx]
    
    move_diff = [[abs((nearest_enemy[0] + nearest_enemy[2])//2),abs((nearest_enemy[1] + nearest_enemy[3])//2)],[abs((previous_enemy[0] + previous_enemy[2])//2),abs((previous_enemy[1] + previous_enemy[3])//2)]]
    move_diff = [move_diff[0][0]-center_x,move_diff[0][1]-center_y],[[move_diff[1][0]-center_x,move_diff[1][1]-center_y]]

    return boxes[closest_idx] if move_diff[1]>move_diff[0] else previous_enemy
    
