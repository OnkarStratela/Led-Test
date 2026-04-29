import board
import neopixel
import time

# --- CONFIGURATION ---
NUM_PIXELS = 19
PIN = board.D12
# --------------------

pixels = neopixel.NeoPixel(PIN, NUM_PIXELS, brightness=0.2, auto_write=False)

# Attempt to turn on the first LED in red
pixels[0] = (255, 0, 0)
pixels.show()
time.sleep(3)

pixels.fill((0, 0, 0))
pixels.show()
print("Test done.")
