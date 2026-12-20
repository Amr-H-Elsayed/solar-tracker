from machine import Pin, ADC, PWM
from time import sleep

# Sensor setup
left_ldr = ADC(Pin(34))
right_ldr = ADC(Pin(35))

left_ldr.atten(ADC.ATTN_11DB)
right_ldr.atten(ADC.ATTN_11DB)

# Servo setup
servo = PWM(Pin(18), freq=50)

angle = 90
MIN_ANGLE = 10
MAX_ANGLE = 170

# Tracking settings
DEADBAND = 100
STEP = 2

def move_servo(angle):
    pulse = 500 + (angle / 180) * 2000
    servo.duty_ns(int(pulse * 1000))

def read_sensors():
    left_total = 0
    right_total = 0

    for _ in range(5):
        left_total += left_ldr.read()
        right_total += right_ldr.read()
        sleep(0.01)

    return left_total // 5, right_total // 5

# Start at center
move_servo(angle)

print("Solar Tracker Started!")

while True:

    left_value, right_value = read_sensors()

    difference = left_value - right_value

    # Wokwi LDR: lower reading means brighter light

    if difference > DEADBAND:
        angle += STEP

    elif difference < -DEADBAND:
        angle -= STEP

    # Restrict servo movement
    angle = max(MIN_ANGLE, min(MAX_ANGLE, angle))

    move_servo(angle)

    print("Left:", left_value,
          "Right:", right_value,
          "Angle:", angle)

    sleep(0.1)