import cv2 as cv
import numpy as np

def enemy_box(frame,result_detection):
    x1,y1,x2,y2 = result_detection
    x1,y1,x2,y2 = int(x1),int(y1),int(x2),int(y2)
    print(f"x1,y1,x2,y2: {x1},{y1},{x2},{y2}")
    cv.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
    return frame

def line_from_center_to_enemy(frame,result_detection):
    x1,y1,x2,y2 = result_detection
    x1,y1,x2,y2 = int(x1),int(y1),int(x2),int(y2)
    height, width = frame.shape[:2]
    center_x,center_y = width // 2, height // 2

    enemy_x = (x1 + x2) // 2
    enemy_y = (y1 + y2) // 2

    cv.line(frame, (center_x,center_y), (enemy_x,enemy_y), (255, 255, 255), 2)

    return frame


