import ctypes
import time
from ctypes import wintypes

user32 = ctypes.windll.user32
h_desk = user32.OpenInputDesktop(0, False, 0x01FF)
if h_desk:
    user32.SetThreadDesktop(h_desk)

PUL = ctypes.POINTER(ctypes.c_ulong)
class MouseInput(ctypes.Structure):
    _fields_ = [("dx", ctypes.c_long),
                ("dy", ctypes.c_long),
                ("mouseData", ctypes.c_ulong),
                ("dwFlags", ctypes.c_ulong),
                ("time", ctypes.c_ulong),
                ("dwExtraInfo", PUL)]

class Input_I(ctypes.Union):
    _fields_ = [("mi", MouseInput)]

class Input(ctypes.Structure):
    _fields_ = [("type", ctypes.c_ulong),
                ("ii", Input_I)]

MOUSEEVENTF_MOVE = 0x0001
MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004
MOUSEEVENTF_ABSOLUTE = 0x8000

def real_click(x, y):
    # Normalized coords
    nx = int(x * 65536 / 1920)
    ny = int(y * 65536 / 1080)
    
    extra = ctypes.c_ulong(0)
    
    # 1. Move
    inp1 = Input(0, Input_I(mi=MouseInput(nx, ny, 0, MOUSEEVENTF_MOVE | MOUSEEVENTF_ABSOLUTE, 0, ctypes.pointer(extra))))
    user32.SendInput(1, ctypes.pointer(inp1), ctypes.sizeof(inp1))
    time.sleep(0.05)
    
    # 2. Down
    inp2 = Input(0, Input_I(mi=MouseInput(nx, ny, 0, MOUSEEVENTF_LEFTDOWN | MOUSEEVENTF_ABSOLUTE, 0, ctypes.pointer(extra))))
    user32.SendInput(1, ctypes.pointer(inp2), ctypes.sizeof(inp2))
    time.sleep(0.08)
    
    # 3. Up
    inp3 = Input(0, Input_I(mi=MouseInput(nx, ny, 0, MOUSEEVENTF_LEFTUP | MOUSEEVENTF_ABSOLUTE, 0, ctypes.pointer(extra))))
    user32.SendInput(1, ctypes.pointer(inp3), ctypes.sizeof(inp3))
    time.sleep(0.1)

# Ensure window 787714 is foreground
user32.ShowWindow(787714, 9)
user32.SwitchToThisWindow(787714, True)
user32.SetForegroundWindow(787714)
time.sleep(0.3)

# Click close button X at (1895, 123)
real_click(1895, 123)
time.sleep(0.5)

import pyautogui
pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\after_real_click_x.png")
print("Clicked X with normalized SendInput")
