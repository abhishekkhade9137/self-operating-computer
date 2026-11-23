import desktop_control
import time

desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)

# Click phone number field
desktop_control.click_mouse(720, 667, button='left', auto_focus=True)
time.sleep(0.2)

# Select all and delete
desktop_control.trigger_hotkey('ctrl', 'a')
time.sleep(0.1)
desktop_control.press_single_key('backspace')
time.sleep(0.3)

desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\after_proper_clear.png')
print('Finished clear test')
