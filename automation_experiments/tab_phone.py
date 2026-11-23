import desktop_control
import time
import pyautogui

h = desktop_control._attach_input_desktop()
desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)
# Click inside LinkedIn input box
desktop_control.click_mouse(500, 586, button='left', auto_focus=True)
time.sleep(0.2)
# Press Tab once -> focuses Country dropdown
pyautogui.press('tab')
time.sleep(0.2)
# Press Tab second time -> focuses Phone number input
pyautogui.press('tab')
time.sleep(0.2)
pyautogui.hotkey('ctrl', 'a')
time.sleep(0.1)
pyautogui.press('backspace')
time.sleep(0.2)
desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\yc_profile_screen.png')
print('Tabbed from LinkedIn and backspaced')
desktop_control._release_input_desktop(h)
