import desktop_control
import ctypes
import time

user32 = desktop_control.user32
h = desktop_control._attach_input_desktop()

hwnd = 3343812 # Chrome_RenderWidgetHostHWND

WM_MOUSEMOVE = 0x0200
WM_LBUTTONDOWN = 0x0201
WM_LBUTTONUP = 0x0202
MK_LBUTTON = 0x0001

def post_click(target_hwnd, scr_x, scr_y):
    # Get window rect
    rect = (ctypes.c_long * 4)()
    user32.GetWindowRect(target_hwnd, rect)
    client_x = scr_x - rect[0]
    client_y = scr_y - rect[1]
    lparam = (client_y << 16) | (client_x & 0xFFFF)
    
    print(f'Posting click to HWND {target_hwnd} at client ({client_x}, {client_y})')
    user32.PostMessageW(target_hwnd, WM_MOUSEMOVE, 0, lparam)
    time.sleep(0.05)
    user32.PostMessageW(target_hwnd, WM_LBUTTONDOWN, MK_LBUTTON, lparam)
    time.sleep(0.08)
    user32.PostMessageW(target_hwnd, WM_LBUTTONUP, 0, lparam)
    time.sleep(0.1)

post_click(hwnd, 1895, 123)
time.sleep(0.5)

desktop_control.capture_screenshot(r'C:\Users\abhis\Videos\Academics\after_post_x.png')
print('Posted click to close button')
desktop_control._release_input_desktop(h)
