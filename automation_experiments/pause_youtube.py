#!/usr/bin/env python3
"""
pause_youtube.py - Automates focusing YouTube, moving to the player,
clicking to pause, measuring mouse coordinate accuracy, and verifying pause state.
"""

import sys
import time
import ctypes
from ctypes import wintypes
from PIL import Image, ImageChops
import pygetwindow as gw
import desktop_control

user32 = ctypes.windll.user32

def is_video_moving(bbox=(300, 200, 1100, 700), delay=0.5):
    """
    Takes two crops of the video region separated by delay seconds.
    Returns True if frames differ (video playing), False if identical (video paused).
    """
    hDesk = desktop_control._attach_input_desktop()
    try:
        import pyautogui
        pyautogui.FAILSAFE = False
        img1 = pyautogui.screenshot(region=bbox)
        time.sleep(delay)
        img2 = pyautogui.screenshot(region=bbox)
        
        diff = ImageChops.difference(img1, img2)
        # Calculate bounding box of differences
        bbox_diff = diff.getbbox()
        if bbox_diff is None:
            return False, 0 # Identical frames -> Paused
        else:
            # Count different pixels
            stat = sum(diff.convert("L").getdata())
            return True, stat # Moving frames -> Playing
    finally:
        desktop_control._release_input_desktop(hDesk)

def main():
    log = []
    miss_count = 0
    errors_faced = []
    
    print("--- [TASK START] PAUSE YOUTUBE VIDEO & ACCURACY AUDIT ---")
    
    # 1. Identify Target Window
    hDesk = desktop_control._attach_input_desktop()
    yt_windows = [w for w in gw.getAllWindows() if "youtube" in w.title.lower()]
    desktop_control._release_input_desktop(hDesk)
    
    if not yt_windows:
        print("[ERROR] No YouTube window found!")
        return
        
    yt_win = yt_windows[0]
    print(f"Target Window: '{yt_win.title}' (HWND: {yt_win._hWnd})")
    log.append(f"Target Window identified: '{yt_win.title}' (HWND: {yt_win._hWnd})")

    # 2. Focus and Raise YouTube Window
    print("\n[STEP 1] Raising and Activating YouTube Window...")
    active_before = user32.GetForegroundWindow()
    success_focus = desktop_control.auto_focus_window("YouTube")
    time.sleep(0.2)
    active_after = user32.GetForegroundWindow()
    
    if active_after != yt_win._hWnd:
        print(f"[WARN] SetForegroundWindow did not immediately switch HWND. Retrying via SwitchToThisWindow...")
        errors_faced.append("Initial SetForegroundWindow did not acquire foreground lock immediately (Windows focus stealing guard).")
        user32.ShowWindow(yt_win._hWnd, 9) # SW_RESTORE
        user32.SwitchToThisWindow(yt_win._hWnd, True)
        time.sleep(0.3)
    
    active_final = user32.GetForegroundWindow()
    print(f"Active Window HWND after raise: {active_final} (Matches YouTube: {active_final == yt_win._hWnd})")
    
    # 3. Check Initial Playback State
    print("\n[STEP 2] Inspecting Initial Motion Delta (Playing vs Paused)...")
    moving, delta = is_video_moving(delay=0.4)
    print(f"Initial State: {'PLAYING (Motion Delta: ' + str(delta) + ')' if moving else 'PAUSED (Zero Delta)'}")
    log.append(f"Initial Playback State: {'PLAYING' if moving else 'PAUSED'}")

    # 4. Target Coordinate: Video Player Center
    # In YouTube standard maximized layout on 1080p, the video player center is around (750, 480)
    target_x, target_y = 750, 480
    print(f"\n[STEP 3] Moving Cursor to Target Video Coordinates ({target_x}, {target_y})...")
    
    # Move
    desktop_control.move_cursor(target_x, target_y, duration=0.1)
    time.sleep(0.05)
    
    # Verify Cursor Position (Accuracy Audit)
    cur_x, cur_y = desktop_control.get_cursor_position()
    pos_error = ((cur_x - target_x)**2 + (cur_y - target_y)**2)**0.5
    print(f"Target: ({target_x}, {target_y}) | Actual Position: ({cur_x}, {cur_y}) | Offset Error: {pos_error:.1f}px")
    
    if pos_error > 2.0:
        miss_count += 1
        errors_faced.append(f"Mouse missed target coordinates: drifted by {pos_error:.1f}px")
    else:
        print(f"[ACCURACY] Mouse hit the exact target with {pos_error:.1f}px error (0 misses).")

    # 5. Dispatch Click
    print("\n[STEP 4] Dispatching Pause Click...")
    desktop_control.click_mouse(target_x, target_y, button="left", clicks=1, auto_focus=True)
    time.sleep(0.5)

    # 6. Verify Post-Click Playback State
    print("\n[STEP 5] Verifying Post-Click Motion Delta...")
    moving_after, delta_after = is_video_moving(delay=0.4)
    print(f"Post-Click State: {'PLAYING (Motion Delta: ' + str(delta_after) + ')' if moving_after else 'PAUSED (Zero Delta)'}")
    
    # If the first click was intercepted by window focus activation, dispatch a second click or press 'k'
    if moving_after and moving:
        print("[NOTICE] Video still moving! The first click was swallowed by Windows activation. Executing second click...")
        errors_faced.append("First click was absorbed by Windows DWM activation (focus-steal). Second click required.")
        miss_count += 1
        desktop_control.click_mouse(target_x, target_y, button="left", clicks=1, auto_focus=False)
        time.sleep(0.5)
        moving_after, delta_after = is_video_moving(delay=0.4)
        print(f"After Second Click: {'PLAYING' if moving_after else 'PAUSED (Zero Delta)'}")

    # Fallback to standard YouTube keyboard shortcut 'k' (toggle play/pause) if still moving
    if moving_after:
        print("[NOTICE] Video still moving! Sending standard YouTube toggle shortcut 'k'...")
        desktop_control.press_single_key('k')
        time.sleep(0.5)
        moving_after, delta_after = is_video_moving(delay=0.4)
        print(f"After 'k' shortcut: {'PLAYING' if moving_after else 'PAUSED (Zero Delta)'}")

    final_paused = not moving_after
    print(f"\n=== FINAL AUDIT RESULT ===")
    print(f"Target Video: '{yt_win.title}'")
    print(f"Final Status: {'PAUSED SUCCESSFULLY' if final_paused else 'STILL PLAYING'}")
    print(f"Total Mouse Misses: {miss_count}")
    print(f"Errors / Interventions Encountered: {len(errors_faced)}")
    for i, err in enumerate(errors_faced, 1):
        print(f"  {i}. {err}")

if __name__ == "__main__":
    main()
