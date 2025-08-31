import time
import detection
import mouse_movement as mm
import pydirectinput

pydirectinput.FAILSAFE = False

def main():
    # Получим размеры экрана один раз
    probe = detection.take_screenshot()
    H, W = probe.shape[0], probe.shape[1]

    # ROI вокруг центра экрана (ускоряет ИИ и уменьшает «рывки»)
    roi_scale = 0.5  # 50% по каждой стороне
    rw, rh = int(W * roi_scale), int(H * roi_scale)
    cx, cy = W // 2, H // 2
    region = (cx - rw // 2, cy - rh // 2, cx + rw // 2, cy + rh // 2)

    target_fps = 30
    frame_dt = 1.0 / target_fps
    alpha = 0.25      # коэффициент сглаживания наведения
    dead = 1          # отсечка микродвижений в пикселях

    try:
        last = 0.0
        while True:
            if not mm.is_side_button_pressed_async(1):
                time.sleep(0.003)
                continue

            now = time.time()
            if now - last < frame_dt:
                continue
            last = now

            img = detection.take_screenshot(region=region)
            xy = detection.enemy_detection(img, enemy_class=1, conf=0.35)
            if xy is None:
                continue

            x1, y1, x2, y2 = xy
            tx = (x1 + x2) * 0.5
            ty = (y1 + y2) * 0.5

            # центр ROI, не всего экрана
            rcx = (region[0] + region[2]) * 0.5
            rcy = (region[1] + region[3]) * 0.5

            dx = (tx - rcx)
            dy = (ty - rcy)

            # сглаживание + шкала чувствительности
            sens = 6.0 * 1.1
            mx = int(alpha * dx * sens)
            my = int(alpha * dy * sens)

            if abs(mx) <= dead and abs(my) <= dead:
                continue

            mm.move_rel_smooth(mx, my, steps=6)

    except KeyboardInterrupt:
        print("\nПрограмма завершена")
    except Exception as e:
        # не скрываем ошибки как в исходном "except: pass"
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()
