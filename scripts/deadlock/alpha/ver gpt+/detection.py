# pip install ultralytics dxcam pillow
from ultralytics import YOLO
import torch
from PIL import ImageGrab
import numpy as np

# --- быстрый захват экрана с ROI через dxcam (fallback -> ImageGrab) ---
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

# --- ленивая загрузка модели, относительный путь, выбор устройства ---
_model = None
def get_model(weights_path="C:\\python\\target_bots\\models\\yolo11l_deadlock.pt"):
    global _model
    if _model is None:
        device = 0 if torch.cuda.is_available() else "cpu"
        _model = YOLO(weights_path)
        _model.to(device)
    return _model

@torch.no_grad()
def enemy_detection(img):
    result = model.predict(
        img,
        save=False,
        device=0,
        conf=0.6, 
        verbose=False)
    
    enemy_indices = torch.where(result[0].boxes.cls == 1.0)
    
    if len(enemy_indices[0]) > 0:
        boxes = result[0].boxes.xyxy[enemy_indices]
        areas = (boxes[:, 2] - boxes[:, 0]) * (boxes[:, 3] - boxes[:, 1])
        closest_idx = torch.argmax(areas)
        return boxes[closest_idx]
    
    return None
