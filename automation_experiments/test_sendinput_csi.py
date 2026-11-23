import ctypes
import time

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

def key_down(vk):
    extra = ctypes.c_ulong(0)
    inp = Input(1, Input_I(ki=KeyBdInput(vk, 0, 0, 0, ctypes.pointer(extra))))
    user32.SendInput(1, ctypes.pointer(inp), ctypes.sizeof(inp))

def key_up(vk):
    extra = ctypes.c_ulong(0)
    inp = Input(1, Input_I(ki=KeyBdInput(vk, 0, 2, 0, ctypes.pointer(extra))))
    user32.SendInput(1, ctypes.pointer(inp), ctypes.sizeof(inp))

# Bring window to foreground
user32.ShowWindow(787714, 9)
user32.SetForegroundWindow(787714)
time.sleep(0.3)

# Send Ctrl + Shift + I
key_down(0x11) # VK_CONTROL
time.sleep(0.05)
key_down(0x10) # VK_SHIFT
time.sleep(0.05)
key_down(0x49) # 'I'
time.sleep(0.1)
key_up(0x49)
time.sleep(0.05)
key_up(0x10)
time.sleep(0.05)
key_up(0x11)
time.sleep(0.5)

import pyautogui
pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\after_sendinput_csi.png")
print("Sent Ctrl+Shift+I via SendInput")
