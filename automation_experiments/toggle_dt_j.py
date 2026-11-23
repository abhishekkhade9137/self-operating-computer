import desktop_control
import time
import pyautogui

h = desktop_control._attach_input_desktop()
desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)
pyautogui.hotkey('ctrl', 'shift', 'j')
time.sleep(0.8)
desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\after_ctrl_shift_j.png')
print('Toggled DevTools via Ctrl+Shift+J')
desktop_control._release_input_desktop(h)
