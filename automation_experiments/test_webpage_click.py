import ctypes
import time
from ctypes import wintypes
import PIL.Image, PIL.ImageChops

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
    nx = int(x * 65536 / 1920)
    ny = int(y * 65536 / 1080)
    extra = ctypes.c_ulong(0)
    
    inp1 = Input(0, Input_I(mi=MouseInput(nx, ny, 0, MOUSEEVENTF_MOVE | MOUSEEVENTF_ABSOLUTE, 0, ctypes.pointer(extra))))
    user32.SendInput(1, ctypes.pointer(inp1), ctypes.sizeof(inp1))
    time.sleep(0.05)
    
    inp2 = Input(0, Input_I(mi=MouseInput(nx, ny, 0, MOUSEEVENTF_LEFTDOWN | MOUSEEVENTF_ABSOLUTE, 0, ctypes.pointer(extra))))
    user32.SendInput(1, ctypes.pointer(inp2), ctypes.sizeof(inp2))
    time.sleep(0.08)
    
    inp3 = Input(0, Input_I(mi=MouseInput(nx, ny, 0, MOUSEEVENTF_LEFTUP | MOUSEEVENTF_ABSOLUTE, 0, ctypes.pointer(extra))))
    user32.SendInput(1, ctypes.pointer(inp3), ctypes.sizeof(inp3))
    time.sleep(0.1)

user32.ShowWindow(787714, 9)
user32.SwitchToThisWindow(787714, True)
user32.SetForegroundWindow(787714)
time.sleep(0.3)

import pyautogui
pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\before_click.png")

# Click on First Name input at (500, 425)
real_click(500, 425)
time.sleep(0.3)

pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\after_click.png")

# Check diff
im1 = PIL.Image.open(r"C:\Users\abhis\Videos\Academics\before_click.png")
im2 = PIL.Image.open(r"C:\Users\abhis\Videos\Academics\after_click.png")
diff = PIL.ImageChops.difference(im1, im2)
print("Diff bbox:", diff.getbbox())
