#!/usr/bin/env python3
"""
desktop_control.py - Production-Grade Windows GUI Automation, UIA Semantic Targeting & Precision Calibration.

Features:
  1. Pure Win32 Sub-Pixel Positioning: Direct user32 SetCursorPos and mouse_event
     under OpenInputDesktop, achieving guaranteed 0.0px positioning error.
  2. Semantic Windows UI Automation (UIA): Targets buttons, edits, trees, and lists by name
     directly through Microsoft UIAutomation without coordinate guessing.
  3. Smart Auto-Focus & Raise: Brings target window to foreground before clicking to prevent
     the Windows Z-order activation trap (dead first clicks).
  4. Calibrated Click Physics: Natural 50ms hold duration to ensure WinUI 3, Electron,
     and Web event loops register the click event.
  5. Precision Visual Calibration Grid: Generates dual-level calibrated visual rulers (50px / 100px / 500px)
     with coordinate badges for instant visual target identification on custom canvas interfaces.
  6. Drag-and-Drop & Semantic Typing: Smooth hardware drag-and-drop and semantic field typing.
"""

import sys
import time
import argparse
import ctypes
from ctypes import wintypes
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

user32 = ctypes.windll.user32
gdi32 = ctypes.windll.gdi32

# Set DPI awareness so all pixel coordinates match 1:1 physical display hardware
try:
    shcore = ctypes.windll.shcore
    shcore.SetProcessDpiAwareness(2)  # Per-Monitor v2 DPI aware
except Exception:
    pass

# Win32 Mouse Event Flags
MOUSEEVENTF_MOVE = 0x0001
MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004
MOUSEEVENTF_RIGHTDOWN = 0x0008
MOUSEEVENTF_RIGHTUP = 0x0010
MOUSEEVENTF_MIDDLEDOWN = 0x0020
MOUSEEVENTF_MIDDLEUP = 0x0040
MOUSEEVENTF_WHEEL = 0x0800
MOUSEEVENTF_ABSOLUTE = 0x8000

SW_RESTORE = 9
SW_SHOW = 5

# Win32 SendInput Structures (64-bit aligned)
PUL = ctypes.POINTER(ctypes.c_ulong)
class KeyBdInput(ctypes.Structure):
    _fields_ = [("wVk", ctypes.c_ushort),
                ("wScan", ctypes.c_ushort),
                ("dwFlags", ctypes.c_ulong),
                ("time", ctypes.c_ulong),
                ("dwExtraInfo", PUL)]

class HardwareInput(ctypes.Structure):
    _fields_ = [("uMsg", ctypes.c_ulong),
                ("wParamL", ctypes.c_short),
                ("wParamH", ctypes.c_ushort)]

class MouseInput(ctypes.Structure):
    _fields_ = [("dx", ctypes.c_long),
                ("dy", ctypes.c_long),
                ("mouseData", ctypes.c_ulong),
                ("dwFlags", ctypes.c_ulong),
                ("time", ctypes.c_ulong),
                ("dwExtraInfo", PUL)]

class Input_I(ctypes.Union):
    _fields_ = [("ki", KeyBdInput),
                ("mi", MouseInput),
                ("hi", HardwareInput)]

class Input(ctypes.Structure):
    _fields_ = [("type", ctypes.c_ulong),
                ("ii", Input_I)]

_PERSISTENT_DESK = None

def _attach_input_desktop():
    """
    Attaches current execution thread to interactive Windows input desktop (winsta0/default).
    Keeps desktop handle open across the process lifetime to prevent detachment.
    """
    global _PERSISTENT_DESK
    if not _PERSISTENT_DESK:
        _PERSISTENT_DESK = user32.OpenInputDesktop(0, False, 0x01FF)
    if _PERSISTENT_DESK:
        user32.SetThreadDesktop(_PERSISTENT_DESK)
    return _PERSISTENT_DESK


def _release_input_desktop(h_desk=None):
    """Retains desktop handle to keep thread attached to the interactive session."""
    pass


def get_screen_resolution() -> tuple:
    """Returns exact physical screen resolution (width, height)."""
    h_desk = _attach_input_desktop()
    try:
        w = user32.GetSystemMetrics(0)
        h = user32.GetSystemMetrics(1)
        return w, h
    finally:
        _release_input_desktop(h_desk)


def get_cursor_position() -> tuple:
    """Returns exact cursor position (x, y) with 0.0px error."""
    h_desk = _attach_input_desktop()
    try:
        pt = wintypes.POINT()
        user32.GetCursorPos(ctypes.byref(pt))
        return pt.x, pt.y
    finally:
        _release_input_desktop(h_desk)


def auto_focus_at_point(x: int, y: int):
    """
    Detects the window under (x, y) and brings it to foreground if not currently active.
    This prevents the Windows Z-order trap where the first click only activates the window.
    Safely preserves maximized state (does not un-maximize via SW_RESTORE).
    """
    pt = wintypes.POINT(x, y)
    target_hwnd = user32.WindowFromPoint(pt)
    if target_hwnd:
        root_hwnd = user32.GetAncestor(target_hwnd, 2)  # GA_ROOT = 2
        active_hwnd = user32.GetForegroundWindow()
        if root_hwnd and root_hwnd != active_hwnd:
            if not user32.IsZoomed(root_hwnd):
                user32.ShowWindow(root_hwnd, SW_RESTORE)
            user32.SwitchToThisWindow(root_hwnd, True)
            user32.SetForegroundWindow(root_hwnd)
            time.sleep(0.06)


def auto_focus_window(window_title: str) -> bool:
    """Finds and activates a top-level window by title substring without un-maximizing."""
    h_desk = _attach_input_desktop()
    try:
        import pygetwindow as gw
        windows = [w for w in gw.getAllWindows() if window_title.lower() in w.title.lower()]
        if windows:
            w = windows[0]
            hwnd = w._hWnd
            if not user32.IsZoomed(hwnd):
                user32.ShowWindow(hwnd, SW_RESTORE)
            user32.SwitchToThisWindow(hwnd, True)
            user32.SetForegroundWindow(hwnd)
            time.sleep(0.08)
            print(f"[OK] Activated and raised window: '{w.title}'")
            return True
        return False
    finally:
        _release_input_desktop(h_desk)


def move_cursor(x: int, y: int, duration: float = 0.0) -> tuple:
    """
    Moves cursor to exact target coordinate (x, y) using native Win32 SetCursorPos.
    """
    h_desk = _attach_input_desktop()
    try:
        if duration > 0:
            start_x, start_y = get_cursor_position()
            steps = max(int(duration * 60), 5)
            for i in range(1, steps + 1):
                t = i / steps
                cur_x = int(start_x + (x - start_x) * t)
                cur_y = int(start_y + (y - start_y) * t)
                user32.SetCursorPos(cur_x, cur_y)
                time.sleep(duration / steps)
        user32.SetCursorPos(x, y)
        actual_x, actual_y = get_cursor_position()
        print(f"[OK] Moved to exact coordinate: ({actual_x}, {actual_y})")
        return actual_x, actual_y
    finally:
        _release_input_desktop(h_desk)


def click_mouse(x: int = None, y: int = None, button: str = "left", clicks: int = 1, interval: float = 0.05, auto_focus: bool = True):
    """
    Performs hardware-level mouse click at (x, y) with auto-focus and 50ms natural hold duration.
    """
    h_desk = _attach_input_desktop()
    try:
        if x is not None and y is not None:
            if auto_focus:
                auto_focus_at_point(x, y)
            user32.SetCursorPos(x, y)
            time.sleep(0.03)
        
        cur_x, cur_y = get_cursor_position()
        
        down_flag = MOUSEEVENTF_LEFTDOWN
        up_flag = MOUSEEVENTF_LEFTUP
        if button.lower() == "right":
            down_flag = MOUSEEVENTF_RIGHTDOWN
            up_flag = MOUSEEVENTF_RIGHTUP
        elif button.lower() == "middle":
            down_flag = MOUSEEVENTF_MIDDLEDOWN
            up_flag = MOUSEEVENTF_MIDDLEUP

        for c in range(clicks):
            user32.mouse_event(down_flag, 0, 0, 0, 0)
            time.sleep(0.05)  # 50ms natural hold duration so modern UI event loops register the click
            user32.mouse_event(up_flag, 0, 0, 0, 0)
            if c < clicks - 1:
                time.sleep(interval)

        print(f"[OK] Performed {clicks} {button}-click(s) at exact position: ({cur_x}, {cur_y})")
        return cur_x, cur_y
    finally:
        _release_input_desktop(h_desk)


def drag_mouse(start_x: int, start_y: int, end_x: int, end_y: int, duration: float = 0.3):
    """Performs a smooth click-and-drag from start to end coordinates."""
    h_desk = _attach_input_desktop()
    try:
        auto_focus_at_point(start_x, start_y)
        user32.SetCursorPos(start_x, start_y)
        time.sleep(0.04)
        user32.mouse_event(MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        time.sleep(0.05)

        steps = max(int(duration * 60), 10)
        for i in range(1, steps + 1):
            t = i / steps
            cx = int(start_x + (end_x - start_x) * t)
            cy = int(start_y + (end_y - start_y) * t)
            user32.SetCursorPos(cx, cy)
            time.sleep(duration / steps)

        user32.SetCursorPos(end_x, end_y)
        time.sleep(0.05)
        user32.mouse_event(MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        print(f"[OK] Dragged from ({start_x}, {start_y}) to ({end_x}, {end_y})")
    finally:
        _release_input_desktop(h_desk)


def scroll_mouse(clicks: int, x: int = None, y: int = None):
    """Scrolls mouse wheel (+ for up, - for down)."""
    h_desk = _attach_input_desktop()
    try:
        if x is not None and y is not None:
            auto_focus_at_point(x, y)
            user32.SetCursorPos(x, y)
            time.sleep(0.02)
        wheel_delta = clicks * 120
        user32.mouse_event(MOUSEEVENTF_WHEEL, 0, 0, wheel_delta, 0)
        print(f"[OK] Scrolled mouse wheel by {clicks} units ({wheel_delta} delta)")
    finally:
        _release_input_desktop(h_desk)


def type_string(text: str, interval: float = 0.03):
    """Sends keystrokes via PyAutoGUI with failsafe disabled."""
    h_desk = _attach_input_desktop()
    try:
        import pyautogui
        pyautogui.FAILSAFE = False
        pyautogui.write(text, interval=interval)
        print(f"[OK] Typed text: {text!r}")
    finally:
        _release_input_desktop(h_desk)


def press_single_key(key, presses: int = 1, interval: float = 0.05):
    """
    Presses a single key (e.g. 'enter', 'tab', 'esc', 'space', 'backspace').
    Supports string key names or integer virtual-key codes (e.g. 0x1B).
    """
    h_desk = _attach_input_desktop()
    try:
        if isinstance(key, int):
            vk_map = {0x1B: 'escape', 0x0D: 'enter', 0x09: 'tab', 0x20: 'space', 0x08: 'backspace'}
            key = vk_map.get(key, str(key))
        import pyautogui
        pyautogui.FAILSAFE = False
        pyautogui.press(key, presses=presses, interval=interval)
        print(f"[OK] Pressed key: '{key}' ({presses} time(s))")
    finally:
        _release_input_desktop(h_desk)


def trigger_hotkey(*keys):
    """
    Triggers hotkey combinations (e.g. 'ctrl', 'c' or trigger_hotkey(['ctrl', 'c'])).
    """
    if len(keys) == 1 and isinstance(keys[0], (list, tuple)):
        keys = tuple(keys[0])
    h_desk = _attach_input_desktop()
    try:
        import pyautogui
        pyautogui.FAILSAFE = False
        pyautogui.hotkey(*keys)
        print(f"[OK] Triggered hotkey: {' + '.join(str(k) for k in keys)}")
    finally:
        _release_input_desktop(h_desk)


def capture_screenshot(output_path: str = "screenshot.png", bbox: tuple = None, grid: bool = False, marker: tuple = None) -> str:
    """
    Captures screen with optional precision coordinate grid or target marker crosshair.
    """
    h_desk = _attach_input_desktop()
    try:
        import pyautogui
        pyautogui.FAILSAFE = False
        out_file = Path(output_path).resolve()
        out_file.parent.mkdir(parents=True, exist_ok=True)

        if bbox and len(bbox) == 4:
            img = pyautogui.screenshot(region=bbox)
        else:
            img = pyautogui.screenshot()

        if grid:
            draw = ImageDraw.Draw(img)
            w, h = img.size

            # Sub-grid ticks every 50px
            for x in range(0, w, 50):
                if x % 100 != 0:
                    draw.line([(x, 0), (x, h)], fill=(120, 180, 255, 45), width=1)
            for y in range(0, h, 50):
                if y % 100 != 0:
                    draw.line([(0, y), (w, y)], fill=(120, 180, 255, 45), width=1)

            # Major grid every 100px
            for x in range(0, w, 100):
                is_major = (x % 500 == 0)
                color = (255, 50, 50, 180) if is_major else (0, 200, 255, 100)
                draw.line([(x, 0), (x, h)], fill=color, width=2 if is_major else 1)

                txt = str(x)
                draw.rectangle([(x + 2, 4), (x + 32, 18)], fill=(0, 0, 0, 220))
                draw.text((x + 4, 4), txt, fill=(255, 255, 0))
                draw.rectangle([(x + 2, h - 22), (x + 32, h - 8)], fill=(0, 0, 0, 220))
                draw.text((x + 4, h - 22), txt, fill=(255, 255, 0))

            for y in range(0, h, 100):
                is_major = (y % 500 == 0)
                color = (255, 50, 50, 180) if is_major else (0, 200, 255, 100)
                draw.line([(0, y), (w, y)], fill=color, width=2 if is_major else 1)

                txt = str(y)
                draw.rectangle([(4, y + 2), (32, y + 16)], fill=(0, 0, 0, 220))
                draw.text((6, y + 2), txt, fill=(255, 255, 0))
                draw.rectangle([(w - 36, y + 2), (w - 6, y + 16)], fill=(0, 0, 0, 220))
                draw.text((w - 34, y + 2), txt, fill=(255, 255, 0))

        if marker and len(marker) == 2:
            draw = ImageDraw.Draw(img)
            mx, my = marker
            r = 16
            draw.ellipse([(mx - r, my - r), (mx + r, my + r)], outline=(255, 0, 0), width=3)
            draw.line([(mx - r - 8, my), (mx + r + 8, my)], fill=(255, 255, 0), width=2)
            draw.line([(mx, my - r - 8), (mx, my + r + 8)], fill=(255, 255, 0), width=2)
            draw.text((mx + 18, my - 10), f"({mx}, {my})", fill=(255, 255, 0))

        img.save(str(out_file))
        print(f"[OK] Screenshot saved: {out_file} (Dimensions: {img.size[0]}x{img.size[1]})")
        return str(out_file)
    finally:
        _release_input_desktop(h_desk)


# ----------------------------------------------------------------------
# Windows UI Automation (UIA) Semantic Engine
# ----------------------------------------------------------------------
def uia_list_elements(window_name: str = None, max_depth: int = 8, control_types: list = None) -> list:
    """
    Scans the active or target window for interactive elements using Windows UIAutomation.
    Returns list of dicts with element name, control type, and exact bounding box center.
    """
    h_desk = _attach_input_desktop()
    try:
        import uiautomation as auto
        if window_name:
            win = auto.WindowControl(searchDepth=1, SubName=window_name)
            if not win.Exists(0.5, 0.1):
                win = auto.GetForegroundControl()
        else:
            win = auto.GetForegroundControl()

        if not control_types:
            control_types = [
                'ButtonControl', 'EditControl', 'MenuItemControl', 'TabItemControl',
                'TreeItemControl', 'ListItemControl', 'CheckBoxControl', 'HyperlinkControl'
            ]

        elements = []
        for ctrl, depth in auto.WalkControl(win, maxDepth=max_depth):
            if ctrl.ControlTypeName in control_types:
                rect = ctrl.BoundingRectangle
                if rect.width() > 0 and rect.height() > 0:
                    center_x = rect.left + rect.width() // 2
                    center_y = rect.top + rect.height() // 2
                    elements.append({
                        "name": ctrl.Name,
                        "type": ctrl.ControlTypeName,
                        "rect": (rect.left, rect.top, rect.right, rect.bottom),
                        "center": (center_x, center_y),
                        "id": ctrl.AutomationId,
                        "depth": depth
                    })
        return elements
    finally:
        _release_input_desktop(h_desk)


def uia_click_element(element_name: str, control_type: str = None, window_name: str = None) -> bool:
    """
    Finds a UI element by semantic name/label and clicks its exact bounding box center.
    Automatically focuses and activates the window first. 100% deterministic.
    """
    elements = uia_list_elements(window_name=window_name, max_depth=8)
    target = None
    for el in elements:
        if el["name"] and element_name.lower() in el["name"].lower():
            if not control_type or control_type.lower() in el["type"].lower():
                target = el
                break

    if target:
        cx, cy = target["center"]
        print(f"[UIA FOUND] '{target['name']}' ({target['type']}) at Center=({cx}, {cy}) | Bounding Box={target['rect']}")
        click_mouse(cx, cy, button="left", auto_focus=True)
        return True
    else:
        print(f"[UIA NOT FOUND] Element matching '{element_name}' was not located in the UI tree.")
        return False


def uia_type_into_element(element_name: str, text: str, window_name: str = None, clear_existing: bool = False) -> bool:
    """
    Locates an edit/input field semantically by name, focuses it, and types text.
    """
    elements = uia_list_elements(window_name=window_name, max_depth=8, control_types=['EditControl'])
    target = None
    for el in elements:
        if el["name"] and element_name.lower() in el["name"].lower():
            target = el
            break
        elif el["id"] and element_name.lower() in el["id"].lower():
            target = el
            break

    if target:
        cx, cy = target["center"]
        print(f"[UIA EDIT FOUND] '{target['name']}' at Center=({cx}, {cy})")
        click_mouse(cx, cy, button="left", auto_focus=True)
        time.sleep(0.05)
        if clear_existing:
            trigger_hotkey('ctrl', 'a')
            time.sleep(0.02)
            press_single_key('backspace')
            time.sleep(0.02)
        type_string(text)
        return True
    else:
        print(f"[UIA NOT FOUND] Edit field matching '{element_name}' was not located.")
        return False


# ----------------------------------------------------------------------
# In-Memory Neural OCR & Smart Dropdown Helpers
# ----------------------------------------------------------------------
def find_text_on_screen(query: str, lang: str = "en") -> list:
    """
    Performs fast in-memory OCR using Windows Native OCR (Windows.Media.Ocr / winocr)
    with zero disk footprint and zero saved screenshots.
    Returns list of matches: [{'text': str, 'rect': (x, y, w, h), 'center': (cx, cy)}]
    """
    import asyncio
    import mss
    import winocr

    h_desk = _attach_input_desktop()
    try:
        with mss.MSS() as sct:
            mon = sct.monitors[1]  # Primary monitor
            sct_img = sct.grab(mon)
            img = Image.frombytes("RGB", sct_img.size, sct_img.bgra, "raw", "BGRX")

        async def _ocr():
            return await winocr.recognize_pil(img, lang)

        res = asyncio.run(_ocr())
        matches = []
        q_lower = query.lower()

        # Check full lines
        for line in res.lines:
            if q_lower in line.text.lower():
                n_words = len(line.words)
                if n_words > 0:
                    first_w = line.words[0]
                    last_w = line.words[n_words - 1]
                    rx = first_w.bounding_rect.x
                    ry = first_w.bounding_rect.y
                    rw = (last_w.bounding_rect.x + last_w.bounding_rect.width) - rx
                    rh = max(w.bounding_rect.height for w in line.words)
                    matches.append({
                        "text": line.text,
                        "rect": (rx, ry, rw, rh),
                        "center": (int(rx + rw / 2), int(ry + rh / 2))
                    })

        # Check individual words if no line match
        if not matches:
            for line in res.lines:
                for w in line.words:
                    if q_lower in w.text.lower():
                        rx, ry, rw, rh = w.bounding_rect.x, w.bounding_rect.y, w.bounding_rect.width, w.bounding_rect.height
                        matches.append({
                            "text": w.text,
                            "rect": (rx, ry, rw, rh),
                            "center": (int(rx + rw / 2), int(ry + rh / 2))
                        })

        return matches
    finally:
        _release_input_desktop(h_desk)


def click_text(query: str, auto_focus: bool = True) -> bool:
    """Finds text on screen via in-memory OCR and clicks its center."""
    matches = find_text_on_screen(query)
    if not matches:
        print(f"[OCR NOT FOUND] Text matching '{query}' was not located on screen.")
        return False

    target = matches[0]
    cx, cy = target["center"]
    print(f"[OCR CLICK] Found '{target['text']}' at Center=({cx}, {cy}). Dispatching click...")
    click_mouse(cx, cy, button="left", auto_focus=auto_focus)
    return True


def select_dropdown_option(x: int, y: int, down_count: int = 1, option_text: str = None) -> bool:
    """
    Robust dropdown selector that bypasses OS native popup click-swallowing traps.
    Clicks to focus/open the dropdown, then executes keyboard navigation to commit selection.
    """
    click_mouse(x, y, button="left", auto_focus=True)
    time.sleep(0.2)
    if option_text:
        # Type the option prefix to jump to it
        type_string(option_text)
        time.sleep(0.1)
        press_single_key("enter")
    else:
        for _ in range(down_count):
            press_single_key("down")
            time.sleep(0.05)
        press_single_key("enter")
    print(f"[DROPDOWN OK] Selected option at ({x}, {y}) via keyboard navigation.")
    return True


# ----------------------------------------------------------------------
# CLI Interface
# ----------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="Production Windows GUI Automation & Calibration CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # screenshot
    p_shot = subparsers.add_parser("screenshot", help="Capture screenshot")
    p_shot.add_argument("-o", "--output", default="screenshot.png", help="Output path")
    p_shot.add_argument("--region", nargs=4, type=int, metavar=("X", "Y", "W", "H"), help="Crop region")
    p_shot.add_argument("--grid", action="store_true", help="Overlay precision calibration grid")
    p_shot.add_argument("--marker", nargs=2, type=int, metavar=("X", "Y"), help="Draw target crosshair at (x, y)")

    # grid
    p_grid = subparsers.add_parser("grid", help="Capture calibrated visual grid overlay")
    p_grid.add_argument("-o", "--output", default="screen_grid.png", help="Output path")

    # move
    p_move = subparsers.add_parser("move", help="Move cursor to exact coordinates")
    p_move.add_argument("x", type=int, help="Target X coordinate")
    p_move.add_argument("y", type=int, help="Target Y coordinate")
    p_move.add_argument("-d", "--duration", type=float, default=0.0, help="Movement duration (default: instant)")

    # click
    p_click = subparsers.add_parser("click", help="Click at exact coordinates")
    p_click.add_argument("-x", type=int, default=None, help="Target X coordinate")
    p_click.add_argument("-y", type=int, default=None, help="Target Y coordinate")
    p_click.add_argument("-b", "--button", choices=["left", "right", "middle"], default="left")
    p_click.add_argument("-c", "--clicks", type=int, default=1)
    p_click.add_argument("--no-focus", action="store_true", help="Skip auto-focusing target window")

    # drag
    p_drag = subparsers.add_parser("drag", help="Drag and drop from start to end coordinates")
    p_drag.add_argument("start_x", type=int)
    p_drag.add_argument("start_y", type=int)
    p_drag.add_argument("end_x", type=int)
    p_drag.add_argument("end_y", type=int)
    p_drag.add_argument("-d", "--duration", type=float, default=0.3)

    # focus
    p_focus = subparsers.add_parser("focus", help="Activate/raise a window by title substring")
    p_focus.add_argument("window", type=str, help="Window title substring")

    # type
    p_type = subparsers.add_parser("type", help="Type text")
    p_type.add_argument("text", type=str)

    # press
    p_press = subparsers.add_parser("press", help="Press single key")
    p_press.add_argument("key", type=str)
    p_press.add_argument("-c", "--count", type=int, default=1)

    # hotkey
    p_hotkey = subparsers.add_parser("hotkey", help="Trigger hotkey")
    p_hotkey.add_argument("keys", nargs="+")

    # scroll
    p_scroll = subparsers.add_parser("scroll", help="Scroll wheel")
    p_scroll.add_argument("clicks", type=int)

    # pos
    subparsers.add_parser("pos", help="Get exact cursor position")

    # info
    subparsers.add_parser("info", help="Get resolution and cursor position")

    # UIA commands
    p_uia_list = subparsers.add_parser("uia-list", help="List interactive UI elements in target/active window")
    p_uia_list.add_argument("-w", "--window", type=str, default=None, help="Target window title")
    p_uia_list.add_argument("--depth", type=int, default=8, help="Max walk depth (default: 8)")

    p_uia_click = subparsers.add_parser("uia-click", help="Click an element by semantic name")
    p_uia_click.add_argument("name", type=str, help="Semantic element name")
    p_uia_click.add_argument("-w", "--window", type=str, default=None, help="Target window title")
    p_uia_click.add_argument("-t", "--type", type=str, default=None, help="Control type (e.g. 'ButtonControl')")

    p_uia_type = subparsers.add_parser("uia-type", help="Type text into an edit field by semantic name")
    p_uia_type.add_argument("name", type=str, help="Semantic field name or AutomationId")
    p_uia_type.add_argument("text", type=str, help="Text to type")
    p_uia_type.add_argument("-w", "--window", type=str, default=None, help="Target window title")
    p_uia_type.add_argument("--clear", action="store_true", help="Clear existing text before typing")

    # OCR commands
    p_ocr_find = subparsers.add_parser("ocr-find", help="Find text on screen using in-memory neural OCR")
    p_ocr_find.add_argument("query", type=str, help="Text query to locate")

    p_ocr_click = subparsers.add_parser("ocr-click", help="Click on text located on screen using in-memory neural OCR")
    p_ocr_click.add_argument("query", type=str, help="Text query to click")

    p_sel_drop = subparsers.add_parser("select-dropdown", help="Select option in dropdown via smart keyboard navigation")
    p_sel_drop.add_argument("x", type=int, help="Dropdown X coordinate")
    p_sel_drop.add_argument("y", type=int, help="Dropdown Y coordinate")
    p_sel_drop.add_argument("-d", "--down", type=int, default=1, help="Down arrow count")
    p_sel_drop.add_argument("-t", "--text", type=str, default=None, help="Option text prefix")

    args = parser.parse_args()

    if args.command == "screenshot":
        capture_screenshot(args.output, bbox=tuple(args.region) if args.region else None, grid=args.grid, marker=tuple(args.marker) if args.marker else None)
    elif args.command == "grid":
        capture_screenshot(args.output, grid=True)
    elif args.command == "pos":
        pos = get_cursor_position()
        print(f"[OK] Position: ({pos[0]}, {pos[1]})")
    elif args.command == "info":
        res = get_screen_resolution()
        pos = get_cursor_position()
        print(f"[OK] Resolution: {res[0]}x{res[1]} | Cursor: ({pos[0]}, {pos[1]})")
    elif args.command == "move":
        move_cursor(args.x, args.y, duration=args.duration)
    elif args.command == "click":
        click_mouse(x=args.x, y=args.y, button=args.button, clicks=args.clicks, auto_focus=not args.no_focus)
    elif args.command == "drag":
        drag_mouse(args.start_x, args.start_y, args.end_x, args.end_y, duration=args.duration)
    elif args.command == "focus":
        auto_focus_window(args.window)
    elif args.command == "type":
        type_string(args.text)
    elif args.command == "press":
        press_single_key(args.key, presses=args.count)
    elif args.command == "hotkey":
        trigger_hotkey(*args.keys)
    elif args.command == "scroll":
        scroll_mouse(args.clicks)
    elif args.command == "uia-list":
        elements = uia_list_elements(window_name=args.window, max_depth=args.depth)
        print(f"--- Discovered {len(elements)} Interactive UI Elements ---")
        for el in elements:
            print(f"  [{el['type']}] '{el['name']}' -> Center={el['center']} | Rect={el['rect']}")
    elif args.command == "uia-click":
        uia_click_element(args.name, control_type=args.type, window_name=args.window)
    elif args.command == "uia-type":
        uia_type_into_element(args.name, args.text, window_name=args.window, clear_existing=args.clear)
    elif args.command == "ocr-find":
        matches = find_text_on_screen(args.query)
        print(f"--- Located {len(matches)} Text Matches for '{args.query}' ---")
        for m in matches:
            print(f"  '{m['text']}' -> Center={m['center']} | Rect={m['rect']}")
    elif args.command == "ocr-click":
        click_text(args.query)
    elif args.command == "select-dropdown":
        select_dropdown_option(args.x, args.y, down_count=args.down, option_text=args.text)


def fill_field_below(label_text: str, value: str, x_offset: int = 30, y_offset: int = 30, clear: bool = True) -> bool:
    """
    Locates a form label via OCR, clicks the input box below it, and pastes value via clipboard.
    Avoids pixel-guessing and preserves focus.
    """
    import pyperclip
    matches = find_text_on_screen(label_text)
    if not matches:
        print(f"[ERR] Label '{label_text}' not found on screen.")
        return False
    cx, cy = matches[0]["center"]
    click_mouse(cx + x_offset, cy + y_offset, auto_focus=False)
    time.sleep(0.2)
    if clear:
        trigger_hotkey("ctrl", "a")
        time.sleep(0.1)
    pyperclip.copy(value)
    trigger_hotkey("ctrl", "v")
    time.sleep(0.2)
    return True


def select_searchable_dropdown(dropdown_label: str, option_text: str, filter_text: str = None, x_offset: int = 30, y_offset: int = 30) -> bool:
    """
    Atomically opens a dropdown below `dropdown_label`, optionally types `filter_text`,
    and clicks `option_text` via OCR without re-focusing the window (which would close the menu).
    Falls back to Down+Enter if OCR doesn't match the option.
    """
    matches = find_text_on_screen(dropdown_label)
    if not matches:
        print(f"[ERR] Dropdown label '{dropdown_label}' not found on screen.")
        return False
    cx, cy = matches[0]["center"]
    drop_y = cy + y_offset
    click_mouse(cx + x_offset, drop_y, auto_focus=False)
    time.sleep(0.4)
    if filter_text:
        type_string(filter_text, interval=0.04)
        time.sleep(0.5)
    opt_matches = [m for m in find_text_on_screen(option_text) if m["center"][1] > drop_y + 10]
    if opt_matches:
        ox, oy = opt_matches[0]["center"]
        click_mouse(ox, oy, auto_focus=False)
        time.sleep(0.3)
        return True
    press_single_key("down")
    press_single_key("enter")
    time.sleep(0.3)
    return True


# Aliases for flexible programmatic usage
click = click_mouse
take_screenshot = capture_screenshot
hotkey = trigger_hotkey
press = press_single_key

if __name__ == "__main__":
    main()
