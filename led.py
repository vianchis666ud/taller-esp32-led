
# led.py - Version 1: Encender LED
from machine import Pin
import time

#El LED integrado suele estar en 2
led = Pin(2, Pin.OUT)

print("Encendiendo LED...")
led.value(1) #1 encendido, 0 apagado
