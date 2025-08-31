import detection
import mouse_movement
import pydirectinput

def main():
    try:
        while True:
            if mouse_movement.is_side_button_pressed():

                screenshot = detection.take_screenshot()
                try:
                    xy = detection.enemy_detection(screenshot).tolist()
                    # print(xy)
                    target_x = (xy[0] + xy[2]) / 2
                    target_y = (xy[1] + xy[3]) / 2

                    # print('target_x,target_y')

                    width, height = screenshot.size
                    center_x,center_y = width // 2, height // 2
                    move_x = target_x - center_x
                    move_y = target_y - center_y
                    # print("move_x,move_y")

                    sensitivity = 6
                    move_x_rel = int(move_x * sensitivity*1.1)
                    move_y_rel = int(move_y * sensitivity*1.1)
                    
                    # print(["move_x_rel,move_y_rel : ",move_x_rel,move_y_rel])
                    pydirectinput.moveRel(move_x_rel,move_y_rel, relative=True)
                    # print("мышь сдвинулась")
                except:
                    pass

    except KeyboardInterrupt:
        print("\nПрограмма завершена")

if __name__ == "__main__":
    main()