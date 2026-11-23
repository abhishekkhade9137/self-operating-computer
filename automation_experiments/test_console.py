import desktop_control
import time
import pyautogui

h = desktop_control._attach_input_desktop()
desktop_control.auto_focus_window('Work at a Startup')
time.sleep(0.3)
desktop_control.click_mouse(1500, 450, button='left', auto_focus=True)
time.sleep(0.2)
pyautogui.typewrite('allow pasting', interval=0.04)
time.sleep(0.1)
pyautogui.press('enter')
time.sleep(0.4)
# Now let's test running a simple console.log
pyautogui.typewrite('console.log("HELLO_FROM_AGENT");', interval=0.03)
time.sleep(0.1)
pyautogui.press('enter')
time.sleep(0.5)
desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\yc_profile_screen.png')
print('Executed test console command')
desktop_control._release_input_desktop(h)
