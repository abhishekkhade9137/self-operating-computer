import desktop_control
import time
import pyautogui

h = desktop_control._attach_input_desktop()
desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.2)
# In DevTools, the close 'X' is at the top right of the DevTools pane: around (1895, 120)
# Let's press Ctrl+Shift+I (toggle DevTools)
pyautogui.hotkey('ctrl', 'shift', 'i')
time.sleep(0.5)
desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\yc_profile_screen.png')
print('Toggled DevTools via Ctrl+Shift+I')
desktop_control._release_input_desktop(h)
