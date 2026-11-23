import desktop_control
import time
import pyautogui

desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)

# Click the country box
desktop_control.click_mouse(550, 667, button='left', auto_focus=True)
time.sleep(0.5)

desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\dropdown_open.png')
print('Clicked country box at (550, 667)')
