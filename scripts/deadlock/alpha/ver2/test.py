import detection
from time import sleep

screenshot = detection.take_screenshot()

print(screenshot)
sleep(10)
print(detection.enemy_detection(screenshot).tolist())