import desktop_control
import time
import PIL.Image, PIL.ImageChops

desktop_control.capture_screenshot(r"C:\Users\abhis\Videos\Academics\before_omnibox_dc.png")

# Click address bar using desktop_control
desktop_control.click_mouse(500, 54, button='left', auto_focus=True)
time.sleep(0.3)

desktop_control.capture_screenshot(r"C:\Users\abhis\Videos\Academics\after_omnibox_dc.png")

im1 = PIL.Image.open(r"C:\Users\abhis\Videos\Academics\before_omnibox_dc.png")
im2 = PIL.Image.open(r"C:\Users\abhis\Videos\Academics\after_omnibox_dc.png")
diff = PIL.ImageChops.difference(im1, im2)
print("Omnibox click via desktop_control diff bbox:", diff.getbbox())
