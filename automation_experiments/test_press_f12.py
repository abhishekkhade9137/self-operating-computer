import desktop_control
import time

desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)

desktop_control.press_single_key('f12')
time.sleep(1.0)

desktop_control.capture_screenshot(r"C:\Users\abhis\Videos\Academics\after_press_f12.png")
print("Pressed F12")
