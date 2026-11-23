import desktop_control
import time
import pyautogui

h = desktop_control._attach_input_desktop()
desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)

# 1. Click LinkedIn input box at (500, 586)
desktop_control.click_mouse(500, 586, button='left', auto_focus=True)
time.sleep(0.3)

# 2. Press Tab -> focuses Country selector
pyautogui.press('tab')
time.sleep(0.3)

# Type 'India'
pyautogui.write('India', interval=0.05)
time.sleep(0.3)
pyautogui.press('enter')
time.sleep(0.3)

# 3. Press Tab -> focuses Phone number input
pyautogui.press('tab')
time.sleep(0.3)

# Clear whatever is in phone input
pyautogui.hotkey('ctrl', 'a')
time.sleep(0.1)
pyautogui.press('backspace')
time.sleep(0.2)
# Type the phone number again: 7977571704
pyautogui.write('7977571704', interval=0.03)
time.sleep(0.3)

desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\after_india_select.png')
desktop_control._release_input_desktop(h)
print('Executed tab and select India test')
