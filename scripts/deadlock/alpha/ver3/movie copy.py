import cv2 as cv
import numpy as np
import detection
import lanes

video = cv.VideoCapture('ver3/Deadlock.mp4')

if not video.isOpened():
    print('ошибка открытия')

cv.waitKey(1)

frame_width = int(video.get(cv.CAP_PROP_FRAME_WIDTH))
frame_height = int(video.get(cv.CAP_PROP_FRAME_HEIGHT))
fps = int(video.get(cv.CAP_PROP_FPS))
total_frames = int(video.get(cv.CAP_PROP_FRAME_COUNT))

fourcc = cv.VideoWriter_fourcc(*'mp4v')  # или 'XVID'
output_video = cv.VideoWriter('output_video.mp4', fourcc, fps, (frame_width, frame_height))

frame_count = 0

cv.namedWindow("Video",cv.WINDOW_NORMAL)
previous_coordinats = [0,0,0,0]

while video.isOpened():
    _, frame = video.read()

    # cv.resizeWindow("Video",1080,1920)

    copy_img=np.copy(frame)

    try:
        coordinats = detection.enemy_detection(copy_img,previous_coordinats,frame_width//2, frame_height//2)
        print(f"coordinats {coordinats}")
        if len(coordinats)>0:
            for i in coordinats: 
                line_img = lanes.enemy_box(copy_img, i)
                line_img = lanes.line_from_center_to_enemy(line_img,i)

        previous_coordinats = coordinats

        output_video.write(line_img)
        cv.imshow("Video",line_img)

    except Exception as e:
        print(f"Ошибка обработки: {e}")
        output_video.write(frame)
        cv.imshow("Video", frame)


    if cv.waitKey(1)& 0xFF ==ord('q'):
        video.release()
        output_video.release()
        cv.destroyAllWindows()
        
    frame_count +=1


video.release()
output_video.release()
cv.destroyAllWindows()
