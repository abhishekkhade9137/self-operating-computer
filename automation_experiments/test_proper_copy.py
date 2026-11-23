import desktop_control
import time
import pyperclip

desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)

# Click inside First Name input box
desktop_control.click_mouse(500, 425, button='left', auto_focus=True)
time.sleep(0.3)

# Use desktop_control's trigger_hotkey (which properly manages the desktop handle!)
desktop_control.trigger_hotkey('ctrl', 'a')
time.sleep(0.2)
desktop_control.trigger_hotkey('ctrl', 'c')
time.sleep(0.3)

copied = pyperclip.paste()
print(f'COPIED TEXT VIA DESKTOP_CONTROL: {copied!r}')
