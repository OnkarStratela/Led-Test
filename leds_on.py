import time
from rpi_ws281x import PixelStrip, Color

# ── Configuration ──────────────────────────────────────────
LED_COUNT      = 18          # Number of LEDs on your strip
LED_PIN        = 12          # GPIO12 (PWM0)
LED_FREQ_HZ    = 800000      # WS2812 signal frequency
LED_DMA        = 10          # DMA channel
LED_BRIGHTNESS = 100         # 0 (off) to 255 (full brightness)
LED_INVERT     = False       # False for most strips
LED_CHANNEL    = 0           # PWM channel (0 for GPIO12/18)
# ────────────────────────────────────────────────────────────

strip = PixelStrip(
    LED_COUNT, LED_PIN, LED_FREQ_HZ,
    LED_DMA, LED_INVERT, LED_BRIGHTNESS, LED_CHANNEL
)
strip.begin()

print(f"Turning on {LED_COUNT} LEDs — white")
for i in range(strip.numPixels()):
    strip.setPixelColor(i, Color(255, 255, 255))  # R, G, B
strip.show()

print("Done! Press Ctrl+C to turn off.")
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\nTurning off LEDs...")
    for i in range(strip.numPixels()):
        strip.setPixelColor(i, Color(0, 0, 0))
    strip.show()
