import desktop_control
import time
import pyautogui

h = desktop_control._attach_input_desktop()
desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)
desktop_control.click_mouse(1410, 392, button='left', auto_focus=True)
time.sleep(0.2)
pyautogui.write('document.title', interval=0.02)
time.sleep(0.2)
pyautogui.press('enter')
time.sleep(0.5)
desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\console_result.png')
desktop_control._release_input_desktop(h)
print('Executed document.title')
