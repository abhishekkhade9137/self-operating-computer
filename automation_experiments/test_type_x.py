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
pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\type_x_before.png")

# Click on First Name input at (500, 431)
user32.SetCursorPos(500, 431)
time.sleep(0.05)
user32.mouse_event(0x0002, 0, 0, 0, 0)
time.sleep(0.05)
user32.mouse_event(0x0004, 0, 0, 0, 0)
time.sleep(0.1)

# Type 'X' (VK 0x58)
user32.keybd_event(0x58, 0, 0, 0)
time.sleep(0.05)
user32.keybd_event(0x58, 0, 2, 0)
time.sleep(0.3)

pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\type_x_after.png")

im1 = PIL.Image.open(r"C:\Users\abhis\Videos\Academics\type_x_before.png")
im2 = PIL.Image.open(r"C:\Users\abhis\Videos\Academics\type_x_after.png")
diff = PIL.ImageChops.difference(im1, im2)
print("Diff bbox after typing X:", diff.getbbox())
