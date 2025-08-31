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
            if img is not None:
                output_queue.put(img)
                print(f"Screenshot taken: {img.shape}")
        except Exception as e:
            print(f"Screenshot error: {e}")

def detection_worker(input_queue, output_queue, stop_event):
    """Процесс для обнаружения врагов"""
    # Инициализируем модель в этом процессе
    detection.get_model()
    print("Detection worker started")
    
    while not stop_event.is_set():
        try:
            img = input_queue.get()
            print(f"Processing image: {img.shape}")
            xy = detection.enemy_detection(img)
            if xy is not None:
                print(f"Enemy detected at: {xy}")
                output_queue.put(xy)
            else:
                print("No enemy detected")
        except Empty:
            continue
        except Exception as e:
            print(f"Detection error: {e}")

def mouse_worker(input_queue, center_x, center_y, stop_event):
    """Процесс для движения мыши"""
    print("Mouse worker started")
    
    while not stop_event.is_set():
        try:
            xy = input_queue.get()
            print(f"Moving to coordinates: {xy}")
            mm.move_mouse(xy, center_x, center_y)
        except Empty:
            continue
        except Exception as e:
            print(f"Mouse error: {e}")

def main():
    probe = detection.take_screenshot()
    if probe is None:
        print("Ошибка: не удалось сделать скриншот")
        return
    
    center_y, center_x = probe.shape[0] // 2, probe.shape[1] // 2
    print(f"Screen center: {center_x}, {center_y}")
    
    # Очереди для обмена данными между процессами
    screenshot_queue = mp.Queue(maxsize=2)
    detection_queue = mp.Queue(maxsize=2)
    stop_event = mp.Event()
    
    print("Starting processes...")
    
    processes = []
    
    try:
        # Создаем процессы
        processes = [
            mp.Process(target=screenshot_worker, args=(screenshot_queue, stop_event)),
            mp.Process(target=detection_worker, args=(screenshot_queue, detection_queue, stop_event)),
            mp.Process(target=mouse_worker, args=(detection_queue, center_x, center_y, stop_event))
        ]
        
        # Запускаем процессы
        for p in processes:
            p.daemon = True
            p.start()
        
        print("All processes started. Press side button to stop.")
        
        # Основной цикл проверки кнопки
        while True:
            if mm.is_side_button_pressed_async():
                print("Side button pressed, stopping processes...")
                stop_event.set()
                break
            time.sleep(0.01)
            
    except KeyboardInterrupt:
        print("Interrupted by user")
    except Exception as e:
        print(f"Ошибка: {e}")
    finally:
        # Гарантируем остановку процессов
        stop_event.set()
        time.sleep(0.5)
        for p in processes:
            if p.is_alive():
                p.terminate()
                p.join(timeout=1.0)
        print("All processes stopped")

if __name__ == "__main__":
    main()