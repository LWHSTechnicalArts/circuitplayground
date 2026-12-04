import time
import board
import digitalio
import neopixel
from adafruit_crickit import crickit

pixels = neopixel.NeoPixel(board.NEOPIXEL, 10, brightness=0.1, auto_write=False)

RED = (255, 0, 0)
YELLOW = (255, 150, 0)
GREEN = (0, 255, 0)
CYAN = (0, 255, 255)
BLUE = (0, 0, 255)
PURPLE = (180, 0, 255)
WHITE = (255, 255, 255)
OFF = (0, 0, 0)

# Setup buttons (built-in to Circuit Playground Express)
button_a = digitalio.DigitalInOut(board.BUTTON_A)
button_a.direction = digitalio.Direction.INPUT
button_a.pull = digitalio.Pull.DOWN
button_b = digitalio.DigitalInOut(board.BUTTON_B)
button_b.direction = digitalio.Direction.INPUT
button_b.pull = digitalio.Pull.DOWN

# Setup LED (using built-in red LED)
led = digitalio.DigitalInOut(board.D13)
led.direction = digitalio.Direction.OUTPUT

# Crickit Motor 1 terminals (the Crickit handles the motor driver for us)
motor_a = crickit.dc_motor_1

# Motor is off initially
motor_a.throttle = 0
led.value = False

print("Motor Control Ready!")
print("Button A = Forward")
print("Button B = Reverse")
print("Both buttons = Stop")

while True:
    # Read button states
    a_pressed = button_a.value
    b_pressed = button_b.value

    # Both buttons pressed = STOP
    if a_pressed and b_pressed:
        motor_a.throttle = 0
        led.value = False
        print("STOP")

    # Button A = Forward
    elif a_pressed:
        motor_a.throttle = 0.8  # 80% speed forward
        led.value = True
        print("Forward")
        pixels.fill(RED)
        pixels.show()

    # Button B = Reverse
    elif b_pressed:
        motor_a.throttle = -0.8  # 80% speed reverse
        led.value = True
        pixels.fill(CYAN)
        pixels.show()
        print("Reverse")

    # No buttons = Stop
    else:
        motor_a.throttle = 0
        led.value = False
        pixels.fill(OFF)
        pixels.show()

    time.sleep(0.1)  # Small delay to prevent too many readings
