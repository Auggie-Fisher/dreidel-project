import time
import board
import digitalio
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode

pins = (
    board.GP3, board.GP4, board.GP5, board.GP6,
    board.GP7, board.GP8, board.GP9,
)
keys = (
    Keycode.A, Keycode.B, Keycode.C, Keycode.D,
    Keycode.E, Keycode.F, Keycode.G,
)

buttons = []
for pin in pins:
    button = digitalio.DigitalInOut(pin)
    button.direction = digitalio.Direction.INPUT
    button.pull = digitalio.Pull.UP
    buttons.append(button)

keyboard = Keyboard(usb_hid.devices)
stable = [False] * len(buttons)
candidate = [False] * len(buttons)
changed_at = [time.monotonic()] * len(buttons)
debounce_seconds = 0.03

while True:
    now = time.monotonic()

    for i, button in enumerate(buttons):
        pressed = not button.value

        if pressed != candidate[i]:
            candidate[i] = pressed
            changed_at[i] = now
        elif candidate[i] != stable[i] and now - changed_at[i] >= debounce_seconds:
            stable[i] = candidate[i]
            if stable[i]:
                keyboard.press(keys[i])
            else:
                keyboard.release(keys[i])

    time.sleep(0.005)
