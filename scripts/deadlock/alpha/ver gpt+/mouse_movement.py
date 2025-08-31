import ctypes
import pydirectinput
user32 = ctypes.windll.user32

VK_XBUTTON1 = 0x05
VK_XBUTTON2 = 0x06

def is_side_button_pressed_async(button=1):
    vk = VK_XBUTTON1 if button == 1 else VK_XBUTTON2
    return (user32.GetAsyncKeyState(vk) & 0x8000) != 0

def move_rel_smooth(dx, dy, steps=6):
    # простое сглаживание: разбить движение на шаги
    if dx == 0 and dy == 0:
        return
    sx = int(dx / steps) if steps else dx
    sy = int(dy / steps) if steps else dy
    for i in range(steps):
        pydirectinput.moveRel(sx, sy, relative=True)
