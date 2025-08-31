from ultralytics import YOLO
import torch
import torchvision

model = YOLO("C:\\python\\target_bots\\models\\yolo11l_deadlock.pt")

result = model.predict(
    'imgs/screenshot_20250821_151734.png',
    save=False,
    device=0)


print(result[0].boxes.cls)
print("------------")

enemy_index=torch.where(result[0].boxes.cls==1.0)
enemy_location = None
try:
    enemy_location=result[0].boxes.xyxy[0]
finally:
    enemy_location = None

print()