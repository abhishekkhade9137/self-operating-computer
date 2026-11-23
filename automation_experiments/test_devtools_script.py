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

if win:
    hwnd = win._hWnd
    user32.ShowWindow(hwnd, 9)
    user32.SwitchToThisWindow(hwnd, True)
    user32.SetForegroundWindow(hwnd)
    time.sleep(0.5)
    
    # Click on the DevTools console prompt line
    pyautogui.click(1410, 392)
    time.sleep(0.3)
    
    # Type into the console
    pyautogui.write('console.log("TESTING 123")', interval=0.02)
    time.sleep(0.2)
    pyautogui.press('enter')
    time.sleep(0.5)
    
    pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\devtools_typed_test.png")
    print("Typed into devtools")
