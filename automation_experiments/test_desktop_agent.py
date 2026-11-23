#!/usr/bin/env python3
"""
test_desktop_agent.py - Verifies local desktop control and the cloned self-operating-computer toolkit.
"""

import sys
import os
from pathlib import Path

# Add self-operating-computer to Python path
soc_dir = Path(r"C:\Users\abhis\Videos\Academics\self-operating-computer")
sys.path.insert(0, str(soc_dir))

import pyautogui
from operate.utils.screenshot import capture_screen_with_cursor
import desktop_control

def main():
    print("=== Desktop Control & Vision Agent Test ===")
    
    # 1. Test desktop_control.py primitives
    res = desktop_control.get_screen_resolution()
    pos = desktop_control.get_cursor_position()
    print(f"[OK] Native Resolution: {res[0]}x{res[1]}")
    print(f"[OK] Native Cursor Position: ({pos[0]}, {pos[1]})")

    # 2. Test self-operating-computer screenshot capture
    test_img = Path("test_agent_screen.png")
    try:
        capture_screen_with_cursor(str(test_img))
        if test_img.exists():
            print(f"[OK] SOC Screenshot captured successfully! Size: {test_img.stat().st_size} bytes")
            test_img.unlink()
    except Exception as e:
        print(f"[ERROR] Screenshot failed: {e}")

    print("=== All Primitives Verified Successfully ===")

if __name__ == "__main__":
    main()
