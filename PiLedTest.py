import socket
import time
from time import sleep

from hal import hal_led as led
from hal import hal_lcd as LCD
from hal import hal_dc_motor as dc_motor
from hal import hal_buzzer as buzzer
from hal import hal_servo as servo
import version as ver

import RPi.GPIO as GPIO #import RPi.GPIO module
from time import sleep

def init():
    GPIO.setmode(GPIO.BCM) #choose BCM mode
    GPIO.setwarnings(False)
    GPIO.setup(22,GPIO.IN) #set GPIO 22 as input


def read_slide_switch():
    ret = 0

    if GPIO.input(22):
        ret = 1

    return ret

def blink_led(delay):
    # Led Blink
    led.init()

    led.set_output(0, 1)
    time.sleep(delay)

    led.set_output(0, 0)
    time.sleep(delay)

init()
while True:
    if read_slide_switch()==1:
        blink_led(0.1)
    else:
        blink_led(1)