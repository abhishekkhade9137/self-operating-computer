import os
import platform
import subprocess
import ctypes
import pyautogui
from PIL import Image, ImageDraw, ImageGrab

def _attach_windows_input_desktop():
    if platform.system() == "Windows":
        try:
            user32 = ctypes.windll.user32
            h_desk = user32.OpenInputDesktop(0, False, 0x01FF)
            if h_desk:
                user32.SetThreadDesktop(h_desk)
            return h_desk
        except Exception:
            pass
    return None

def _release_windows_input_desktop(h_desk):
    if h_desk and platform.system() == "Windows":
        try:
            user32 = ctypes.windll.user32
            user32.CloseDesktop(h_desk)
        except Exception:
            pass

def capture_screen_with_cursor(file_path):
    user_platform = platform.system()

    if user_platform == "Windows":
        h_desk = _attach_windows_input_desktop()
        try:
            screenshot = pyautogui.screenshot()
            screenshot.save(file_path)
        finally:
            _release_windows_input_desktop(h_desk)
    elif user_platform == "Linux":
        import Xlib.display
        import Xlib.X
        import Xlib.Xutil
        screen = Xlib.display.Display().screen()
        size = screen.width_in_pixels, screen.height_in_pixels
        screenshot = ImageGrab.grab(bbox=(0, 0, size[0], size[1]))
        screenshot.save(file_path)
    elif user_platform == "Darwin":  # (Mac OS)
        subprocess.run(["screencapture", "-C", file_path])
    else:
        print(f"The platform you're using ({user_platform}) is not currently supported")

def compress_screenshot(raw_screenshot_filename, screenshot_filename):
    with Image.open(raw_screenshot_filename) as img:
        if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):
            background = Image.new('RGB', img.size, (255, 255, 255))
            background.paste(img, mask=img.split()[3])
            background.save(screenshot_filename, 'JPEG', quality=85)
        else:
            img.convert('RGB').save(screenshot_filename, 'JPEG', quality=85)
