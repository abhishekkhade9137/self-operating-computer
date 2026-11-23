import desktop_control
import time
import pyautogui

# Click directly into the phone number box
desktop_control.click_mouse(720, 667, button='left', auto_focus=False)
time.sleep(0.2)

# Select all
pyautogui.hotkey('ctrl', 'a')
time.sleep(0.1)

# Backspace
pyautogui.press('backspace')
time.sleep(0.3)

pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\after_activated_clear.png")
print("Cleared phone input in activated window")
