import ctypes
import time
import pyautogui

user32 = ctypes.windll.user32
h_desk = user32.OpenInputDesktop(0, False, 0x01FF)
if h_desk:
    user32.SetThreadDesktop(h_desk)

# Click phone number field
pyautogui.click(720, 667)
time.sleep(0.1)

# Select all
pyautogui.hotkey('ctrl', 'a')
time.sleep(0.1)

# Backspace
pyautogui.press('backspace')
time.sleep(0.3)

pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\after_pure_clear.png")
print("Executed pure clear while desktop attached")
