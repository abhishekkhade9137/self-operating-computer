import ctypes
from ctypes import wintypes

user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32

h_desk = user32.OpenInputDesktop(0, False, 0x01FF)
if h_desk:
    user32.SetThreadDesktop(h_desk)

fg = user32.GetForegroundWindow()
target_tid = user32.GetWindowThreadProcessId(fg, None)
cur_tid = kernel32.GetCurrentThreadId()

print(f"Foreground HWND: {fg}, ThreadId: {target_tid}, Cur ThreadId: {cur_tid}")

user32.AttachThreadInput(cur_tid, target_tid, True)
focused_hwnd = user32.GetFocus()
user32.AttachThreadInput(cur_tid, target_tid, False)

buf_cls = ctypes.create_unicode_buffer(256)
buf_txt = ctypes.create_unicode_buffer(256)
user32.GetClassNameW(focused_hwnd, buf_cls, 256)
user32.GetWindowTextW(focused_hwnd, buf_txt, 256)
print(f"Focused HWND: {focused_hwnd}, Class: {buf_cls.value!r}, Text: {buf_txt.value!r}")
