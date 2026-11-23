import desktop_control
import time
import pyautogui

h = desktop_control._attach_input_desktop()
desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)
# Click directly into the phone number text field
desktop_control.click_mouse(720, 667, button='left', auto_focus=True)
time.sleep(0.2)
pyautogui.hotkey('ctrl', 'a')
time.sleep(0.1)
pyautogui.press('backspace')
time.sleep(0.3)
desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\phone_cleared.png')
desktop_control._release_input_desktop(h)
print('Clicked phone field and cleared text')
