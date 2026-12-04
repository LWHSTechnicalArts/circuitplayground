# adapted from Adafruit
# SPDX-License-Identifier: MIT
# Crickit Capacitive Touch Piano with Tones

import time
import array
import math
import board
import digitalio
from audiocore import RawSample
from audioio import AudioOut
from adafruit_crickit import crickit

# Setup touch sensors (the Crickit's 4 touch pads)
touch_1 = crickit.touch_1
touch_2 = crickit.touch_2
touch_3 = crickit.touch_3
touch_4 = crickit.touch_4

# Enable the built-in speaker (sound also goes to the Crickit speaker through A0)
speaker_enable = digitalio.DigitalInOut(board.SPEAKER_ENABLE)
speaker_enable.direction = digitalio.Direction.OUTPUT
speaker_enable.value = True
audio = AudioOut(board.A0)

SAMPLERATE = 8000

# Define frequencies for each pad (musical notes)
FREQ_1 = 262  # C4
FREQ_2 = 294  # D4
FREQ_3 = 330  # E4
FREQ_4 = 349  # F4

# Function to generate a sine wave for a given frequency
def generate_sine_wave(frequency):
    length = SAMPLERATE // frequency
    sine_wave = array.array("H", [0] * length)
    for i in range(length):
        # Calculate sine wave value and ensure it fits in unsigned 16-bit range (0-65535)
        value = int((math.sin(math.pi * 2 * i / length) + 1) * 32767.5)
        # Clamp value to valid range
        if value > 65535:
            value = 65535
        elif value < 0:
            value = 0
        sine_wave[i] = value
    return RawSample(sine_wave)

# Pre-generate all the sine waves
wave_1 = generate_sine_wave(FREQ_1)
wave_2 = generate_sine_wave(FREQ_2)
wave_3 = generate_sine_wave(FREQ_3)
wave_4 = generate_sine_wave(FREQ_4)

print("Touch sensor piano ready!")

while True:
    if touch_1.value:
        print("Touch 1 touched!")
        audio.play(wave_1, loop=True)
        while touch_1.value:
            time.sleep(0.01)
        audio.stop()
    elif touch_2.value:
        print("Touch 2 touched!")
        audio.play(wave_2, loop=True)
        while touch_2.value:
            time.sleep(0.01)
        audio.stop()
    elif touch_3.value:
        print("Touch 3 touched!")
        audio.play(wave_3, loop=True)
        while touch_3.value:
            time.sleep(0.01)
        audio.stop()
    elif touch_4.value:
        print("Touch 4 touched!")
        audio.play(wave_4, loop=True)
        while touch_4.value:
            time.sleep(0.01)
        audio.stop()

    time.sleep(0.01)
