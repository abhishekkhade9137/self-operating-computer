import desktop_control
import time
import pyautogui

h = desktop_control._attach_input_desktop()
desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)

# Click inside First Name input box
desktop_control.click_mouse(500, 425, button='left', auto_focus=True)
time.sleep(0.2)

# Select all and copy to clipboard to verify what is focused
pyautogui.hotkey('ctrl', 'a')
time.sleep(0.1)
pyautogui.hotkey('ctrl', 'c')
time.sleep(0.2)

import pyperclip
copied = pyperclip.paste()
print(f'COPIED TEXT FROM (500, 425): {copied!r}')

desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\click_firstname_test.png')
desktop_control._release_input_desktop(h)
