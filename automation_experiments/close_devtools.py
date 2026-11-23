import desktop_control
import time
import pyautogui

h = desktop_control._attach_input_desktop()
desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)
pyautogui.press('f12')
time.sleep(0.5)
desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\yc_profile_screen.png')
print('Closed DevTools')
desktop_control._release_input_desktop(h)
