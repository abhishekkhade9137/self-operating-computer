import desktop_control
import time
import pyautogui

h = desktop_control._attach_input_desktop()
desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)
desktop_control.click_mouse(1450, 450, button='left', auto_focus=True)
time.sleep(0.3)
pyautogui.write('console.log("HELLO AGENT")', interval=0.01)
time.sleep(0.2)
pyautogui.press('enter')
time.sleep(0.5)
desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\console_test.png')
print('Typed into console')
desktop_control._release_input_desktop(h)
