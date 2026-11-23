import desktop_control
import time

desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)

# Use desktop_control's trigger_hotkey which properly maintains the input desktop!
desktop_control.trigger_hotkey('ctrl', 'shift', 'j')
time.sleep(1.0)

desktop_control.capture_screenshot(r"C:\Users\abhis\Videos\Academics\after_trigger_hotkey_j.png")
print("Triggered hotkey ctrl+shift+j")
