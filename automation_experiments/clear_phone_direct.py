import desktop_control
import time
import pyautogui

h = desktop_control._attach_input_desktop()
desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)
# Click directly inside the phone number text box at (787, 667)
desktop_control.click_mouse(787, 667, button='left', auto_focus=True)
time.sleep(0.1)
# Triple click to select all text in the input
desktop_control.click_mouse(787, 667, button='left', auto_focus=False)
desktop_control.click_mouse(787, 667, button='left', auto_focus=False)
time.sleep(0.1)
pyautogui.hotkey('ctrl', 'a')
time.sleep(0.1)
pyautogui.press('backspace')
time.sleep(0.1)
pyautogui.press('delete')
time.sleep(0.3)
desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\yc_profile_screen.png')
print('Attempted to clear phone input')
desktop_control._release_input_desktop(h)
