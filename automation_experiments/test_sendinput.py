import desktop_control
import ctypes
import time
from ctypes import wintypes

user32 = ctypes.windll.user32

PUL = ctypes.POINTER(ctypes.c_ulong)
class KeyBdInput(ctypes.Structure):
    _fields_ = [("wVk", ctypes.c_ushort),
                ("wScan", ctypes.c_ushort),
                ("dwFlags", ctypes.c_ulong),
                ("time", ctypes.c_ulong),
                ("dwExtraInfo", PUL)]

class HardwareInput(ctypes.Structure):
    _fields_ = [("uMsg", ctypes.c_ulong),
                ("wParamL", ctypes.c_short),
                ("wParamH", ctypes.c_ushort)]

class MouseInput(ctypes.Structure):
    _fields_ = [("dx", ctypes.c_long),
                ("dy", ctypes.c_long),
                ("mouseData", ctypes.c_ulong),
                ("dwFlags", ctypes.c_ulong),
                ("time", ctypes.c_ulong),
                ("dwExtraInfo", PUL)]

class Input_I(ctypes.Union):
    _fields_ = [("ki", KeyBdInput),
                ("mi", MouseInput),
                ("hi", HardwareInput)]

class Input(ctypes.Structure):
    _fields_ = [("type", ctypes.c_ulong),
                ("ii", Input_I)]

def send_click(x, y):
    user32.SetCursorPos(x, y)
    time.sleep(0.05)
    
    # Left down
    extra = ctypes.c_ulong(0)
    ii_ = Input_I()
    ii_.mi = MouseInput(0, 0, 0, 0x0002, 0, ctypes.pointer(extra)) # MOUSEEVENTF_LEFTDOWN
    x_input = Input(ctypes.c_ulong(0), ii_)
    user32.SendInput(1, ctypes.pointer(x_input), ctypes.sizeof(x_input))
    time.sleep(0.05)
    
    # Left up
    ii_.mi = MouseInput(0, 0, 0, 0x0004, 0, ctypes.pointer(extra)) # MOUSEEVENTF_LEFTUP
    x_input = Input(ctypes.c_ulong(0), ii_)
    user32.SendInput(1, ctypes.pointer(x_input), ctypes.sizeof(x_input))
    time.sleep(0.05)

def send_key(vk):
    extra = ctypes.c_ulong(0)
    ii_ = Input_I()
    ii_.ki = KeyBdInput(vk, 0, 0, 0, ctypes.pointer(extra))
    x_input = Input(ctypes.c_ulong(1), ii_)
    user32.SendInput(1, ctypes.pointer(x_input), ctypes.sizeof(x_input))
    time.sleep(0.05)
    ii_.ki = KeyBdInput(vk, 0, 0x0002, 0, ctypes.pointer(extra)) # KEYEVENTF_KEYUP
    x_input = Input(ctypes.c_ulong(1), ii_)
    user32.SendInput(1, ctypes.pointer(x_input), ctypes.sizeof(x_input))
    time.sleep(0.05)

# Test clicking First Name input box at (500, 431)
desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)

# Triple click to select all text in the box
send_click(500, 431)
time.sleep(0.05)
send_click(500, 431)
time.sleep(0.05)
send_click(500, 431)
time.sleep(0.2)

# Copy to clipboard
# Ctrl down
extra = ctypes.c_ulong(0)
ii_ = Input_I()
ii_.ki = KeyBdInput(0x11, 0, 0, 0, ctypes.pointer(extra)) # VK_CONTROL
x_input = Input(ctypes.c_ulong(1), ii_)
user32.SendInput(1, ctypes.pointer(x_input), ctypes.sizeof(x_input))
time.sleep(0.05)

# C down & up
send_key(0x43) # 'C'
time.sleep(0.05)

# Ctrl up
ii_.ki = KeyBdInput(0x11, 0, 0x0002, 0, ctypes.pointer(extra))
x_input = Input(ctypes.c_ulong(1), ii_)
user32.SendInput(1, ctypes.pointer(x_input), ctypes.sizeof(x_input))
time.sleep(0.2)

import pyperclip
print(f'COPIED VIA SENDINPUT: {pyperclip.paste()!r}')
