import time
import keyboard

print("5 seconds to click Slowroads and start a run...")
time.sleep(5)

print("Holding w for 2 seconds...")
keyboard.press('w')   # or 'w'
time.sleep(2)
keyboard.release('w')
print("Done.")
