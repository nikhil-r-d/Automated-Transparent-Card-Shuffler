import RPi.GPIO as GPIO
import time
import argparse

# --- Configuration ---
STEP_PIN = [22,18]
DIR_PIN = [27,17]
EN_PIN = [23,24]


GPIO.setmode(GPIO.BCM)
GPIO.setup(STEP_PIN[0], GPIO.OUT)
GPIO.setup(DIR_PIN[0], GPIO.OUT)
GPIO.setup(EN_PIN[0], GPIO.OUT)
GPIO.setup(STEP_PIN[1], GPIO.OUT)
GPIO.setup(DIR_PIN[1], GPIO.OUT)
GPIO.setup(EN_PIN[1], GPIO.OUT)

# Argument logic
parser = argparse.ArgumentParser()
parser.add_argument("action", choices=['start', 'stop'], help="Start or Stop the motor")
parser.add_argument("--steps", type=int, default=200, help="Number of steps")
args = parser.parse_args()

def start_motor(steps):
    print(f"Engaging motor for {steps} steps...")
    GPIO.output(EN_PIN[0], GPIO.LOW)
    GPIO.output(EN_PIN[1], GPIO.LOW)
    GPIO.output(DIR_PIN[0], GPIO.HIGH)
    GPIO.output(DIR_PIN[1], GPIO.LOW)

    for _ in range(steps):
        for motor in range(2):
            GPIO.output(STEP_PIN[motor], GPIO.HIGH)
            time.sleep(0.0003)
            GPIO.output(STEP_PIN[motor], GPIO.LOW)
            time.sleep(0.0003)

    print("Movement finished. Motor remains locked/holding.")


if args.action == 'start':
    try:
        start_motor(args.steps)
    except KeyboardInterrupt:
        print('Motor stopped')