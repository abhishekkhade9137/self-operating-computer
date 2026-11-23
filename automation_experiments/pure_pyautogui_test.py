import pyautogui
import time
import pygetwindow as gw

# Find the window using pygetwindow
win = None
for w in gw.getAllWindows():
    if "work at a startup" in w.title.lower():
        win = w
        break

if win:
    print("Found window:", win.title)
    win.activate()
    time.sleep(0.5)
    
    # Click on the country box at (550, 667)
    pyautogui.click(550, 667)
    time.sleep(0.5)
    
    # Capture screenshot
    pyautogui.screenshot(r"C:\Users\abhis\Videos\Academics\pure_pyautogui_test.png")
    print("Clicked and saved screenshot")
else:
    print("Window not found")
