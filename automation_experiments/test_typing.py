import ctypes
import time
from test_webpage_click import real_click

user32 = ctypes.windll.user32
h_desk = user32.OpenInputDesktop(0, False, 0x01FF)
if h_desk:
    user32.SetThreadDesktop(h_desk)

PUL = ctypes.POINTER(ctypes.c_ulong)
class KeyBdInput(ctypes.Structure):
    _fields_ = [("wVk", ctypes.c_ushort),
                ("wScan", ctypes.c_ushort),
                ("dwFlags", ctypes.c_ulong),
                ("time", ctypes.c_ulong),
                ("dwExtraInfo", PUL)]

class Input_I(ctypes.Union):
    _fields_ = [("ki", KeyBdInput)]

class Input(ctypes.Structure):
    _fields_ = [("type", ctypes.c_ulong),
                ("ii", Input_I)]

def send_key(vk):
    extra = ctypes.c_ulong(0)
    inp1 = Input(1, Input_I(ki=KeyBdInput(vk, 0, 0, 0, ctypes.pointer(extra))))
    user32.SendInput(1, ctypes.pointer(inp1), ctypes.sizeof(inp1))
    time.sleep(0.05)
    inp2 = Input(1, Input_I(ki=KeyBdInput(vk, 0, 0x0002, 0, ctypes.pointer(extra))))
    user32.SendInput(1, ctypes.pointer(inp2), ctypes.sizeof(inp2))
    time.sleep(0.05)

user32.ShowWindow(787714, 9)
user32.SetForegroundWindow(787714)
time.sleep(0.3)

# Click on First Name input
real_click(500, 425)
time.sleep(0.2)

# Press End key (0x23)
send_key(0x23)
time.sleep(0.1)

# Press Backspace (0x08)
send_key(0x08)
time.sleep(0.3)

import pyautogui
pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\after_backspace_test.png")
print("Clicked and sent backspace")
