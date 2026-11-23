import desktop_control
import time
import pyautogui

h = desktop_control._attach_input_desktop()
desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)
desktop_control.click_mouse(500, 300, button='left', auto_focus=True)
time.sleep(0.2)
pyautogui.press('pagedown')
time.sleep(0.4)
desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\yc_profile_screen.png')
print('Clicked page at (500, 300) and pagedown')
desktop_control._release_input_desktop(h)
