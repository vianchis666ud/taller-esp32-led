
# led.py - Version 2: Parpadeo
from machine import Pin
import time

#El LED integrado suele estar en 2
led = Pin(2, Pin.OUT)


print("Iniciando secuencia de paradeo...")
while True:
    led.value(1)
    time.sleep(0.5)
    led.value(0)
    time.sleep(0.5)
