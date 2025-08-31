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

# Модель будет инициализироваться при первом вызове
_model = None

def get_model():
    global _model
    if _model is None:
        _model = YOLO("C:\\python\\target_bots\\models\\yolo11l_deadlock.pt")
    return _model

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

@torch.no_grad()
def enemy_detection(img):
    model = get_model()
    result = model.predict(
        img,
        save=False,
        device=0,
        conf=0.6,
        verbose=False  # Убрать вывод для многопроцессности
    )
    
    if len(result[0].boxes) == 0:
        return None
    
    # Искать всех врагов
    enemy_indices = torch.where(result[0].boxes.cls == 1.0)
    
    if len(enemy_indices[0]) > 0:
        # Выбрать ближайшего врага (самый большой bbox)
        boxes = result[0].boxes.xyxy[enemy_indices]
        areas = (boxes[:, 2] - boxes[:, 0]) * (boxes[:, 3] - boxes[:, 1])
        closest_idx = torch.argmax(areas)
        return boxes[closest_idx].cpu().numpy()  # Конвертируем в numpy array
    return None