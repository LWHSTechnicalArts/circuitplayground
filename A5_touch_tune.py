# adapted from Adafruit
# SPDX-License-Identifier: MIT

import time
import array
import math
import board
import digitalio
from audiocore import RawSample
from audioio import AudioOut
from adafruit_crickit import crickit

# A5 is used by the Crickit (I2C), so use the Crickit's Touch 1 pad instead
touch_pad = crickit.touch_1

# Enable the built-in speaker (sound also goes to the Crickit speaker through A0)
speaker_enable = digitalio.DigitalInOut(board.SPEAKER_ENABLE)
speaker_enable.direction = digitalio.Direction.OUTPUT
speaker_enable.value = True
audio = AudioOut(board.A0)

SAMPLERATE = 8000

# Function to generate a sine wave for a given frequency
def generate_sine_wave(frequency):
    length = SAMPLERATE // frequency
    sine_wave = array.array("H", [0] * length)
    for i in range(length):
        value = int((math.sin(math.pi * 2 * i / length) + 1) * 32767.5)
        if value > 65535:
            value = 65535
        elif value < 0:
            value = 0
        sine_wave[i] = value
    return RawSample(sine_wave)


notes = [
    (523, 0.1),   # C5
    (659, 0.1),   # E5
    (784, 0.1),   # G5
    (1047, 0.2),  # C6
    (784, 0.2),   # G5
    (1047, 0.3),  # C6
]

# Pre-generate the sine waves
waves = [(generate_sine_wave(freq), duration) for freq, duration in notes]

print("Touch Crickit Touch 1")

while True:
    if touch_pad.value:
        print("Touch 1 touched!")

        # Play the tune sequence
        for wave, duration in waves:
            audio.play(wave, loop=True)
            time.sleep(duration)
            audio.stop()
            time.sleep(0.01)

        # Wait for touch release
        while touch_pad.value:
            time.sleep(0.01)

    time.sleep(0.01)
