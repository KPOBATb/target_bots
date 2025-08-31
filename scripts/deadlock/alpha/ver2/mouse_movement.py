import pydirectinput
import ctypes

def move_mouse(x,y):

    pydirectinput.moveRel(x, y, relative=True)

import ctypes
from ctypes import wintypes

# Определяем константы
VK_XBUTTON1 = 0x05
VK_XBUTTON2 = 0x06

user32 = ctypes.windll.user32

def is_side_button_pressed(button=1):
    """
    Проверяет, нажата ли боковая кнопка мыши
    
    Args:
        button: 1 для XBUTTON1, 2 для XBUTTON2
    
    Returns:
        bool: True если кнопка нажата
    """
    if button == 1:
        vk_code = VK_XBUTTON1
    elif button == 2:
        vk_code = VK_XBUTTON2
    else:
        raise ValueError("button должен быть 1 или 2")
    
    # GetKeyState возвращает состояние кнопки
    # Старший бит (0x8000) указывает на нажатие
    if user32.GetKeyState(vk_code) & 0x8000 != 0:
        print("боковая кнопка мыши нажата")
    return user32.GetKeyState(vk_code) & 0x8000 != 0

# Альтернативный вариант с GetAsyncKeyState (более надежный для проверки состояния)
def is_side_button_pressed_async(button=1):
    """
    Проверяет нажатие боковой кнопки с помощью GetAsyncKeyState
    """
    if button == 1:
        vk_code = VK_XBUTTON1
    elif button == 2:
        vk_code = VK_XBUTTON2
    else:
        raise ValueError("button должен быть 1 или 2")
    
    # GetAsyncKeyState лучше подходит для проверки текущего состояния
    return user32.GetAsyncKeyState(vk_code) & 0x8000 != 0
