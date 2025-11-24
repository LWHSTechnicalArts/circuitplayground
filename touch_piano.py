# adapted from Adafruit
# SPDX-License-Identifier: MIT
# Circuit Playground Capacitive Touch with Tones

import time
import array
import math
import board
import touchio
import digitalio
from audiocore import RawSample
from audioio import AudioOut

# Setup touch sensors
touch_A1 = touchio.TouchIn(board.A1)
touch_A2 = touchio.TouchIn(board.A2)
touch_A3 = touchio.TouchIn(board.A3)
touch_A4 = touchio.TouchIn(board.A4)
touch_A5 = touchio.TouchIn(board.A5)
touch_A6 = touchio.TouchIn(board.A6)
touch_TX = touchio.TouchIn(board.TX)

# Enable the speaker
speaker_enable = digitalio.DigitalInOut(board.SPEAKER_ENABLE)
speaker_enable.direction = digitalio.Direction.OUTPUT
speaker_enable.value = True
audio = AudioOut(board.SPEAKER)

SAMPLERATE = 8000

# Define frequencies for each sensor (musical notes)
FREQ_A1 = 262  # C4
FREQ_A2 = 294  # D4
FREQ_A3 = 330  # E4
FREQ_A4 = 349  # F4
FREQ_A5 = 392  # G4
FREQ_A6 = 440  # A4
FREQ_TX = 494  # B4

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
wave_A1 = generate_sine_wave(FREQ_A1)
wave_A2 = generate_sine_wave(FREQ_A2)
wave_A3 = generate_sine_wave(FREQ_A3)
wave_A4 = generate_sine_wave(FREQ_A4)
wave_A5 = generate_sine_wave(FREQ_A5)
wave_A6 = generate_sine_wave(FREQ_A6)
wave_TX = generate_sine_wave(FREQ_TX)

print("Touch sensor piano ready!")

while True:
    if touch_A1.value:
        print("A1 touched!")
        audio.play(wave_A1, loop=True)
        while touch_A1.value:
            time.sleep(0.01)
        audio.stop()
    elif touch_A2.value:
        print("A2 touched!")
        audio.play(wave_A2, loop=True)
        while touch_A2.value:
            time.sleep(0.01)
        audio.stop()
    elif touch_A3.value:
        print("A3 touched!")
        audio.play(wave_A3, loop=True)
        while touch_A3.value:
            time.sleep(0.01)
        audio.stop()
    elif touch_A4.value:
        print("A4 touched!")
        audio.play(wave_A4, loop=True)
        while touch_A4.value:
            time.sleep(0.01)
        audio.stop()
    elif touch_A5.value:
        print("A5 touched!")
        audio.play(wave_A5, loop=True)
        while touch_A5.value:
            time.sleep(0.01)
        audio.stop()
    elif touch_A6.value:
        print("A6 touched!")
        audio.play(wave_A6, loop=True)
        while touch_A6.value:
            time.sleep(0.01)
        audio.stop()
    elif touch_TX.value:
        print("TX touched!")
        audio.play(wave_TX, loop=True)
        while touch_TX.value:
            time.sleep(0.01)
        audio.stop()
    
    time.sleep(0.01)
