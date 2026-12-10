from adafruit_circuitplayground.express import cpx
import time


# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
# - Initialize variables
# - Define functions
# - And so on
# Note	Frequency
# C	523
# D	587
# E	659
# F	699
# G	784
# A	880
# B	988
# C	1047

while True:
    if cpx.touch_A1:
        cpx.start_tone(523)
        cpx.pixels.fill((255, 0, 0))
        time.sleep(0.2)
        cpx.pixels.fill((0, 0, 0))
        cpx.stop_tone()

    if cpx.touch_A2:
        cpx.start_tone(587)
        cpx.pixels.fill((0, 255, 0))
        time.sleep(0.2)
        cpx.pixels.fill((0, 0, 0))
        cpx.stop_tone()

    if cpx.touch_A3:
        cpx.start_tone(659)
        cpx.pixels.fill((0, 0, 255))
        time.sleep(0.2)
        cpx.pixels.fill((0, 0, 0))
        cpx.stop_tone()

    if cpx.touch_A4:
        cpx.start_tone(699)
        cpx.pixels.fill((255, 255, 0))
        time.sleep(0.2)
        cpx.pixels.fill((0, 0, 0))
        cpx.stop_tone()

    if cpx.touch_A5:
        cpx.start_tone(784)
        cpx.pixels.fill((255, 255, 255))
        time.sleep(0.2)
        cpx.pixels.fill((0, 0, 0    ))
        cpx.stop_tone()

    if cpx.touch_A6:
        cpx.start_tone(880)
        cpx.pixels.fill((255, 0, 255))
        time.sleep(0.2)
        cpx.pixels.fill((0, 0, 0))
        cpx.stop_tone()

    if cpx.touch_A7:
        cpx.start_tone(988)
        cpx.pixels.fill((255, 165, 0))
        time.sleep(0.2)
        cpx.pixels.fill((0, 0, 0))
        cpx.stop_tone()

    if cpx.button_a:
        cpx.start_tone(1047)
        cpx.pixels.fill((128, 0, 128))
        time.sleep(0.2)
        cpx.pixels.fill((0, 0, 0))
        cpx.stop_tone()