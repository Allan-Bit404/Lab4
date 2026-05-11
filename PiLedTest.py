import time
import src.hal.hal_input_switch as input
import RPi.GPIO as GPIO

LED_PIN = 24
SWITCH_PIN = 22

GPIO.setmode(GPIO.BCM)

def init():
    GPIO.setup(SWITCH_PIN, GPIO.IN)
    GPIO.setup(LED_PIN, GPIO.OUT)

    while True:

        if input.read_slide_switch() == 0:
            GPIO.output(LED_PIN, GPIO.LOW)

        else:
            GPIO.output(LED_PIN, GPIO.HIGH)
            time.sleep(0.1)

            GPIO.output(LED_PIN, GPIO.LOW)
            time.sleep(0.1)


init()