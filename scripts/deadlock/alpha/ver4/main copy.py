import detection
import mouse_movement as mm
import threading
from queue import Queue



def detection_worker(screenshot_queue, result_queue):
    while True:
        screenshot = screenshot_queue.get()
        if screenshot is None:  # Сигнал остановки
            break
        result = detection.enemy_detection(screenshot)
        result_queue.put(result)

def main():
    screenshot_queue = Queue()
    result_queue = Queue()
    
    # Запуск worker-потока
    worker_thread = threading.Thread(
        target=detection_worker, 
        args=(screenshot_queue, result_queue)
    )
    worker_thread.daemon = True
    worker_thread.start()
    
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
                    
    except KeyboardInterrupt:
        screenshot_queue.put(None)
        worker_thread.join()

    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()
