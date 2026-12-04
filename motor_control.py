import time
import board
import digitalio
from adafruit_crickit import crickit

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
        motor_a.throttle = 0.5  # forward
        led.value = True
        print("Forward")

    # Button B = Reverse
    elif b_pressed:
        motor_a.throttle = -0.5  # reverse
        led.value = True
        print("Reverse")

    time.sleep(0.1)  # Small delay to prevent too many readings
