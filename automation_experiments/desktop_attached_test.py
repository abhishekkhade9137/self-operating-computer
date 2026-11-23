import ctypes
import time
import pyautogui
import pygetwindow as gw

user32 = ctypes.windll.user32
h_desk = user32.OpenInputDesktop(0, False, 0x01FF)
if h_desk:
    user32.SetThreadDesktop(h_desk)

win = None
for w in gw.getAllWindows():
    if "work at a startup" in w.title.lower():
        win = w
        break

print("Found window:", win.title if win else None)

if win:
    hwnd = win._hWnd
    user32.ShowWindow(hwnd, 9) # SW_RESTORE
    user32.SwitchToThisWindow(hwnd, True)
    user32.SetForegroundWindow(hwnd)
    time.sleep(0.5)
    
    # Click on the country box at (550, 667)
    pyautogui.click(550, 667)
    time.sleep(0.5)
    
    # Capture screenshot
    pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\desktop_attached_test.png")
    print("Clicked and saved screenshot")
