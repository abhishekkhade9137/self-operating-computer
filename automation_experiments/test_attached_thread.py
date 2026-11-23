import ctypes
import time
import PIL.Image, PIL.ImageChops

user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32

h_desk = user32.OpenInputDesktop(0, False, 0x01FF)
if h_desk:
    user32.SetThreadDesktop(h_desk)

fg = 787714
target_tid = user32.GetWindowThreadProcessId(fg, None)
cur_tid = kernel32.GetCurrentThreadId()

user32.ShowWindow(fg, 9)
user32.SetForegroundWindow(fg)
time.sleep(0.2)

import pyautogui
pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\attached_test_before.png")

# Attach thread input
user32.AttachThreadInput(cur_tid, target_tid, True)
try:
    user32.SetFocus(fg)
    time.sleep(0.05)
    
    # Click at (500, 431) - First Name
    user32.SetCursorPos(500, 431)
    time.sleep(0.05)
    user32.mouse_event(0x0002, 0, 0, 0, 0)
    time.sleep(0.05)
    user32.mouse_event(0x0004, 0, 0, 0, 0)
    time.sleep(0.1)
    
    # Type 'Z' (VK 0x5A)
    user32.keybd_event(0x5A, 0, 0, 0)
    time.sleep(0.05)
    user32.keybd_event(0x5A, 0, 2, 0)
    time.sleep(0.2)
finally:
    user32.AttachThreadInput(cur_tid, target_tid, False)

pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\attached_test_after.png")

im1 = PIL.Image.open(r"C:\Users\abhis\Videos\Academics\attached_test_before.png")
im2 = PIL.Image.open(r"C:\Users\abhis\Videos\Academics\attached_test_after.png")
diff = PIL.ImageChops.difference(im1, im2)
print("Diff bbox after attached thread typing:", diff.getbbox())
