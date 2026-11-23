import desktop_control
import time

desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)

# Click near the right end of the number
desktop_control.click_mouse(765, 667, button='left', auto_focus=True)
time.sleep(0.2)

# Press backspace 15 times
desktop_control.press_single_key('backspace', presses=15, interval=0.05)
time.sleep(0.3)

desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\after_backspaces.png')
print('Sent 15 backspaces')
