# Dreidel Project

Pico firmware for the seven-button input device. The Raspberry Pi Pico appears
to the Raspberry Pi 5 as a USB keyboard and sends one key per button.

## Button mapping

Connect each normally-open button between the listed GPIO and GND. The Pico's
internal pull-ups are enabled, so no external pull-up resistors are needed.

| Button | Pico GPIO | Pico header pin | Key sent |
| --- | --- | ---: | --- |
| 1 | GP2 | 4 | A |
| 2 | GP3 | 5 | B |
| 3 | GP4 | 6 | C |
| 4 | GP5 | 7 | D |
| 5 | GP6 | 9 | E |
| 6 | GP7 | 10 | F |
| 7 | GP8 | 11 | G |

Use any Pico GND pin for the other side of each button. Do not connect 5 V to a
GPIO pin.

## Install

1. Install the CircuitPython UF2 for the original Raspberry Pi Pico (RP2040).
2. Copy the `adafruit_hid` folder from the matching CircuitPython library bundle
   into `CIRCUITPY/lib/`.
3. Copy this repository's `code.py` to the root of `CIRCUITPY`.
4. Connect the Pico to the Raspberry Pi with a USB data cable.

The program debounces button transitions and sends a key-down on press and a
key-up on release. In Scratch, use a `when [key] pressed` event for each key.
The Scratch page must have focus to receive keyboard input.
