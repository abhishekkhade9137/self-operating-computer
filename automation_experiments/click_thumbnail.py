import desktop_control
import time
import pyautogui

desktop_control.click_mouse(1062, 880, button='left', auto_focus=False)
time.sleep(0.5)
pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\after_click_thumbnail.png")
print("Clicked My Profile thumbnail")
