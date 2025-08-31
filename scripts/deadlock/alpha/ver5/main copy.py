import detection
import mouse_movement as mm

def main():

    probe = detection.take_screenshot()
    center_y,center_x = probe.shape[0]//2, probe.shape[1]//2
    print("start")
    try:
        while True:
            if mm.is_side_button_pressed_async():
                img = detection.take_screenshot()
                xy = detection.enemy_detection(img)
                if xy is None:
                    continue
                mm.move_mouse(xy,center_x, center_y)


    except Exception as e:
        print(f"Ошибка: {e}")



if __name__ == "__main__":
    main()