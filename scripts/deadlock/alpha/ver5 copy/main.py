import detection
import mouse_movement as mm
import multiprocessing as mp
import time
from queue import Empty

def screenshot_worker(output_queue, stop_event):
    """Процесс для захвата скриншотов"""
    while not stop_event.is_set():
        try:
            img = detection.take_screenshot()
            output_queue.put(img)
            print(1)
            print(f'type img:{type(img)}')
            print(img.shape)
        except Exception as e:
            print(f"Screenshot error: {e}")

def detection_worker(input_queue, output_queue, stop_event):
    """Процесс для обнаружения врагов"""
    while not stop_event.is_set():
        try:
            img = input_queue.get()
            print(img.shape)
            xy = detection.enemy_detection(img)
            print(2)
            print(f'type img:{type(img)}')
            print(xy)
            if xy is not None:
                print(22)
                output_queue.put(xy)
        except Empty:
            continue
        except Exception as e:
            print(f"Detection error: {e}")

def mouse_worker(input_queue, center_x, center_y, stop_event):
    """Процесс для движения мыши"""
    while not stop_event.is_set():
        try:
            print('3')
            xy = input_queue.get()
            print('33')
            mm.move_mouse(xy, center_x, center_y)
            print('333')
            stop_event.is_set()
        except Empty:
            continue
        except Exception as e:
            print(f"Mouse error: {e}")

def main():
    probe = detection.take_screenshot()
    center_y, center_x = probe.shape[0] // 2, probe.shape[1] // 2
    
    # Очереди для обмена данными между процессами
    screenshot_queue = mp.Queue()
    detection_queue = mp.Queue()
    stop_event = mp.Event()
    
    print("start")
    
    try:
        # Создаем процессы
        processes = [
            mp.Process(target=screenshot_worker, args=(screenshot_queue, stop_event)),
            mp.Process(target=detection_worker, args=(screenshot_queue, detection_queue, stop_event)),
            mp.Process(target=mouse_worker, args=(detection_queue, center_x, center_y, stop_event))
        ]
        
        # Запускаем процессы
        for p in processes:
            p.start()
        
        # Основной цикл проверки кнопки
        while True:
            if mm.is_side_button_pressed_async():
                # Останавливаем процессы при нажатии кнопки
                stop_event.set()
                break
            time.sleep(0.01)
            
    except Exception as e:
        print(f"Ошибка: {e}")
    finally:
        # Гарантируем остановку процессов
        stop_event.set()
        for p in processes:
            p.join(timeout=1.0)
            if p.is_alive():
                p.terminate()


if __name__ == "__main__":
    main()