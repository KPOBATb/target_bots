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

@torch.no_grad()
def enemy_detection(img,previous_enemy,center_x,center_y):
    result = model.predict(
        img,
        save=False,
        device=0,
        conf=0.6,  # Добавить порог уверенности
        verbose=False  # Убрать лишний вывод
    )
    
    # Искать всех врагов, а не только первого
    enemy_indices = torch.where(result[0].boxes.cls == 1.0)
    print(f"enemy_indices {enemy_indices}")
    if len(enemy_indices[0]) > 0:
        # # Выбрать ближайшего врага (самый большой bbox)
        boxes = result[0].boxes.xyxy[enemy_indices]
        # areas = abs(boxes[:, 2] + boxes[:, 0])//2 - (abs((previous_enemy[0] + previous_enemy[2])//2)) + abs(boxes[:, 3] + boxes[:, 1]) - (abs((previous_enemy[1] + previous_enemy[3])//2))
        # closest_idx = torch.argmin(areas)
        # nearest_enemy = boxes[closest_idx].tolist()
        return result[0].boxes.xyxy[enemy_indices]
    else:
        return previous_enemy