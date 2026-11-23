import desktop_control
import time
import pyautogui

desktop_control.click_mouse(1017, 1055, button='left', auto_focus=False)
time.sleep(0.5)
pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\after_taskbar_click.png")
print("Clicked Opera on taskbar")
