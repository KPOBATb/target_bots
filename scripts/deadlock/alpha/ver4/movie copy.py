
from vidgear.gears import ScreenGear
import cv2 as cv
import detection
import mouse_movement as mm

stream = ScreenGear().start()

# probe = detection.take_screenshot()
# center_y,center_x = probe.shape[0]//2, probe.shape[1]//2

while True:
    frame = stream.read()
    if frame is None:
        break
    new_width, new_height = 1920,1080
    frame = cv.resize(frame, (new_width, new_height))

    if mm.is_side_button_pressed_async():
        cv.circle(frame,(50,50),50,(0,255,0))
        img = detection.take_screenshot()
        xy = detection.enemy_detection(img)
        if xy is None:
            continue


    cv.imshow("Output Frame", frame)
    key = cv.waitKey(1) & 0xFF
    if key == ord("q"):
        break
# close output window
cv2.destroyAllWindows()
# safely close video stream
stream.stop()