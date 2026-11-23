import win32gui

def enum_cb(h, _):
    t = win32gui.GetWindowText(h)
    if 'Work at a Startup' in t:
        print(h, t, win32gui.GetWindowRect(h))

win32gui.EnumWindows(enum_cb, None)
