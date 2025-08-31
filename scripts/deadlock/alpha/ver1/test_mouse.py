import ctypes
import time

# Константы Windows API
MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004
VK_LBUTTON = 0x01

user32 = ctypes.windll.user32

def is_left_button_pressed():
    """Проверяет, нажата ли левая кнопка мыши"""
    return user32.GetKeyState(VK_LBUTTON) & 0x8000 != 0

def move_mouse_right(distance=10):
    """Двигает мышь вправо"""
    # Получаем текущую позицию мыши
    class POINT(ctypes.Structure):
        _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]
    
    point = POINT()
    user32.GetCursorPos(ctypes.byref(point))
    
    # Двигаем вправо
    new_x = point.x + distance
    user32.SetCursorPos(new_x, point.y)

def main():
    print("Двигаем мышь вправо при зажатой левой кнопке...")
    print("Нажмите Ctrl+C для выхода")
    
    try:
        while True:
            if is_left_button_pressed():
                move_mouse_right(5)  # Двигаем на 5 пикселей вправо
                time.sleep(0.01)     # Небольшая задержка для плавности
            else:
                time.sleep(0.01)     # Проверяем реже, когда кнопка не нажата
                
    except KeyboardInterrupt:
        print("\nПрограмма завершена")

if __name__ == "__main__":
    main()