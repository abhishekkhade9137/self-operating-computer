import desktop_control
import time
import pyautogui

h = desktop_control._attach_input_desktop()
desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.2)
desktop_control.click_mouse(1895, 125, button='left', auto_focus=True)
time.sleep(0.5)
desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\yc_profile_screen.png')
print('Clicked DevTools close X')
desktop_control._release_input_desktop(h)
