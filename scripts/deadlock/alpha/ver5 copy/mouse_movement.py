import ctypes
import pydirectinput
user32 = ctypes.windll.user32

VK_XBUTTON1 = 0x05
VK_XBUTTON2 = 0x06

def is_side_button_pressed_async(button=1):
    vk = VK_XBUTTON1 if button == 1 else VK_XBUTTON2
    return (user32.GetAsyncKeyState(vk) & 0x8000) != 0



def move_mouse(xy,center_x,center_y, sensitivity=6):

    x1, y1, x2, y2 = xy

    x = (x1+x2)//2
    y = (y1+y2)//2

    move_x = x - center_x
    move_y = y - center_y

    move_x_rel = int(move_x * sensitivity*1.1)
    move_y_rel = int(move_y * sensitivity*1.1)
    pydirectinput.moveRel(move_x_rel,move_y_rel, relative=True)

