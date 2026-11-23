import ctypes
import time
import pyautogui

user32 = ctypes.windll.user32
h_desk = user32.OpenInputDesktop(0, False, 0x01FF)
if h_desk:
    user32.SetThreadDesktop(h_desk)

pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\before_omnibox.png")

# Click on address bar
pyautogui.click(500, 54)
time.sleep(0.3)

pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\after_omnibox.png")

import PIL.Image, PIL.ImageChops
im1 = PIL.Image.open(r"C:\Users\abhis\Videos\Academics\before_omnibox.png")
im2 = PIL.Image.open(r"C:\Users\abhis\Videos\Academics\after_omnibox.png")
diff = PIL.ImageChops.difference(im1, im2)
print("Omnibox click diff bbox:", diff.getbbox())
