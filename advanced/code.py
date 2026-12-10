from adafruit_circuitplayground.express import cpx
import time

# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
# - Initialize variables
# - Define functions
# - And so on
music_store = []
rip = False

C = (523, (255, 0, 0))
D = (587, (0, 255, 0))
E = (659, (0, 0, 255))
F = (699, (255, 255, 0))
G = (784, (255, 255, 255))
A = (880, (255, 0, 255))
B = (988, (255, 165, 0))




def recording():
    global rip
    if cpx.button_a:
        while cpx.button_a:
            time.sleep(0.05)

        if rip == False:
            music_store.clear()
            rip = True
            cpx.red_led = True
            print("Recording in progress...")


        else:
            rip = False
            cpx.red_led = False
            print("Recording Done")

    if rip == True:

        if cpx.touch_A1:
            music_store.append(C)
            cpx.start_tone(523)
            time.sleep(0.2)
            cpx.stop_tone()

        if cpx.touch_A2:
            music_store.append(D)
            cpx.start_tone(587)
            time.sleep(0.2)
            cpx.stop_tone()

        if cpx.touch_A3:
            music_store.append(E)
            cpx.start_tone(659)
            time.sleep(0.2)
            cpx.stop_tone()

        if cpx.touch_A4:
            music_store.append(F)
            cpx.start_tone(699)
            time.sleep(0.2)
            cpx.stop_tone()

        if cpx.touch_A5:
            music_store.append(G)
            cpx.start_tone(784)
            time.sleep(0.2)
            cpx.stop_tone()

        if cpx.touch_A6:
            music_store.append(A)
            cpx.start_tone(880)
            time.sleep(0.2)
            cpx.stop_tone()

        if cpx.touch_A7:
            music_store.append(B)
            cpx.start_tone(988)
            time.sleep(0.2)
            cpx.stop_tone()

    if rip == False:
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
            cpx.pixels.fill((0, 0, 0))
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

    if cpx.button_b and rip == False:
        while cpx.button_b:
            time.sleep(0.05)
        if len(music_store) > 0:
            print("Replaying...")
            cpx.pixels[0]= (0, 255, 0)
            for character in music_store:
                note = character[0]
                light = character[1]
                cpx.start_tone(note)
                for i in range(1, 10):
                    cpx.pixels[i] = light
                time.sleep(0.2)
                for i in range(1, 10):
                    cpx.pixels[i] = (0,0,0)
                cpx.stop_tone()
        else:
            print("Not enough notes in recording library.")
while True:
    recording()