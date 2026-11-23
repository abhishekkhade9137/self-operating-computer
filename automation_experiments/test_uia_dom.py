import uiautomation as auto
import time

win = auto.WindowControl(searchDepth=1, ClassName="OperaWindowClass")
if not win.Exists(1, 0.1):
    win = auto.WindowControl(searchDepth=1, SubName="Work at a Startup")

print("Found window:", win.Name, win.NativeWindowHandle)

# Wake up Chromium accessibility
doc = win.DocumentControl()
if doc.Exists(2, 0.1):
    print("Found Document:", doc.Name)
    # List all EditControls and ButtonControls inside the document
    edits = doc.GetChildren()
    print("Children count:", len(edits))
    for c in doc.GetChildren():
        print(f"Child: {c.ControlTypeName} | Name: {c.Name!r} | Rect: {c.BoundingRectangle}")
else:
    print("Document not found directly, walking descendants...")
    for c in win.GetChildren():
        print(f"Top child: {c.ControlTypeName} | Name: {c.Name!r} | Class: {c.ClassName}")
