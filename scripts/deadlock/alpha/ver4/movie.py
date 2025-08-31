import detection
import mouse_movement as mm
import cv2 as cv

def main():
    cv.waitKey(1)
    cv.namedWindow("Video",cv.WINDOW_NORMAL)


    try:
        while True:
            if cv.waitKey(1)& 0xFF ==ord('q'):
                video.release()
                cv.destroyAllWindows()
            
            if mm.is_side_button_pressed_async():
                img = detection.take_screenshot()
                xy = detection.enemy_detection(img)
            
            cv.imshow('image',img)
        
    except:
        pass
    cv.destroyAllWindows()



if __name__ == "__main__":
    main()


    # import required libraries
from vidgear.gears import ScreenGear
import cv2

# open video stream with default parameters
stream = ScreenGear().start()
while True:
    # read frames from stream
    frame = stream.read()
    # check for frame if Nonetype
    if frame is None:
        break

    # {do something with the frame here}

    # Show output window
    cv2.imshow("Output Frame", frame)
    # check for 'q' key if pressed
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
# close output window
cv2.destroyAllWindows()
# safely close video stream
stream.stop()