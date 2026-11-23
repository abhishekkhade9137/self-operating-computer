import ctypes
import time
import PIL.Image, PIL.ImageChops

user32 = ctypes.windll.user32
h_desk = user32.OpenInputDesktop(0, False, 0x01FF)
if h_desk:
    user32.SetThreadDesktop(h_desk)

user32.ShowWindow(787714, 9)
user32.SwitchToThisWindow(787714, True)
user32.SetForegroundWindow(787714)
time.sleep(0.3)

import pyautogui
pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\move_test_before.png")

def proper_click(x, y):
    user32.SetCursorPos(x, y)
    time.sleep(0.03)
    # Synthesize relative mouse move to force WM_MOUSEMOVE in Chromium
    user32.mouse_event(0x0001, 1, 1, 0, 0) # MOUSEEVENTF_MOVE
    time.sleep(0.03)
    user32.mouse_event(0x0001, -1, -1, 0, 0) # MOUSEEVENTF_MOVE back
    time.sleep(0.05)
    user32.mouse_event(0x0002, 0, 0, 0, 0) # MOUSEEVENTF_LEFTDOWN
    time.sleep(0.06)
    user32.mouse_event(0x0004, 0, 0, 0, 0) # MOUSEEVENTF_LEFTUP
    time.sleep(0.05)

# Click on First Name input at (500, 431)
proper_click(500, 431)
time.sleep(0.2)

pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\move_test_after.png")

im1 = PIL.Image.open(r"C:\Users\abhis\Videos\Academics\move_test_before.png")
im2 = PIL.Image.open(r"C:\Users\abhis\Videos\Academics\move_test_after.png")
diff = PIL.ImageChops.difference(im1, im2)
print("Diff bbox after proper_click:", diff.getbbox())
