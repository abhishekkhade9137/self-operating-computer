import ctypes
import time
import pyautogui

user32 = ctypes.windll.user32
h_desk = user32.OpenInputDesktop(0, False, 0x01FF)
if h_desk:
    user32.SetThreadDesktop(h_desk)

# Drag from right to left across 7977571704
pyautogui.moveTo(770, 667)
time.sleep(0.1)
pyautogui.dragTo(680, 667, duration=0.3, button='left')
time.sleep(0.3)

pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\after_drag.png")
print("Dragged across digits")
