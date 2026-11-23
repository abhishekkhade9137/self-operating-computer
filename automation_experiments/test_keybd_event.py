import ctypes
import time
import PIL.Image

user32 = ctypes.windll.user32
h_desk = user32.OpenInputDesktop(0, False, 0x01FF)
if h_desk:
    user32.SetThreadDesktop(h_desk)

# Activate window
user32.ShowWindow(787714, 9)
user32.SwitchToThisWindow(787714, True)
user32.SetForegroundWindow(787714)
time.sleep(0.3)

# Click at (800, 670) - right side of phone input box
user32.SetCursorPos(800, 670)
time.sleep(0.05)
user32.mouse_event(0x0002, 0, 0, 0, 0) # MOUSEEVENTF_LEFTDOWN
time.sleep(0.05)
user32.mouse_event(0x0004, 0, 0, 0, 0) # MOUSEEVENTF_LEFTUP
time.sleep(0.1)

# Press Backspace 15 times using keybd_event
for _ in range(15):
    user32.keybd_event(0x08, 0, 0, 0) # VK_BACK down
    time.sleep(0.02)
    user32.keybd_event(0x08, 0, 2, 0) # VK_BACK up
    time.sleep(0.02)

time.sleep(0.3)

import pyautogui
pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\after_keybd_backspace.png")
print("Clicked (800, 670) and sent 15 backspaces via keybd_event")
