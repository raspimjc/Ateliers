# PIANO SIMPLE A HUIT BOUTONS
#
# Chaque bouton joue une note de la gamme et allume la LED NeoPixel associee
# pendant la lecture du son.

import math
import struct
import time
from machine import I2S, Pin
from neopixel import Neopixel
from constantes import (
    PIN_BP1, PIN_BP2, PIN_BP3, PIN_BP4,
    PIN_BP5, PIN_BP6, PIN_BP7, PIN_BP8,
    PIN_SON_I2S_SCK, PIN_SON_I2S_WS, PIN_SON_I2S_SD, PIN_NEOPIXEL
)


# Frequences des notes
DO = 261.63
RE = 293.66
MI = 329.63
FA = 349.23
SOL = 392.00
LA = 440.00
SI = 493.88
DO_AIGU = 523.25

# Notes jouees par les boutons 1 a 8
NOTES = [DO, RE, MI, FA, SOL, LA, SI, DO_AIGU]

# Broches des boutons 1 a 8 configurees dans constantes.py
boutons = [
    Pin(PIN_BP1, Pin.IN, Pin.PULL_UP),
    Pin(PIN_BP2, Pin.IN, Pin.PULL_UP),
    Pin(PIN_BP3, Pin.IN, Pin.PULL_UP),
    Pin(PIN_BP4, Pin.IN, Pin.PULL_UP),
    Pin(PIN_BP5, Pin.IN, Pin.PULL_UP),
    Pin(PIN_BP6, Pin.IN, Pin.PULL_UP),
    Pin(PIN_BP7, Pin.IN, Pin.PULL_UP),
    Pin(PIN_BP8, Pin.IN, Pin.PULL_UP),
]

# Couleurs des LEDs 1 a 8
COULEURS = [
    (255, 0, 0),
    (255, 0, 0),
    (0, 0, 255),
    (0, 0, 255),
    (0, 255, 0),
    (0, 255, 0),
    (255, 255, 0),
    (255, 255, 0),
]

# Ruban de 8 LEDs NeoPixel
leds = Neopixel(8, 0, PIN_NEOPIXEL, "GRB")
leds.brightness(15)
leds.clear()
leds.show()

# Module I2S
son = I2S(0, sck=Pin(PIN_SON_I2S_SCK), ws=Pin(PIN_SON_I2S_WS), sd=Pin(PIN_SON_I2S_SD), mode=I2S.TX, bits=16, format=I2S.MONO, rate=22050, ibuf=4000)


def jouer_note(frequence):
    nombre_echantillons = 6615
    volume = 8000
    son_a_jouer = bytearray(nombre_echantillons * 2)
    angle = 0
    pas_angle = 2 * math.pi * frequence / 22050

    for numero in range(nombre_echantillons):
        valeur = int(volume * math.sin(angle))
        struct.pack_into("<h", son_a_jouer, numero * 2, valeur)
        angle += pas_angle

    son.write(son_a_jouer)


try:
    while True:
        for numero in range(8):
            if boutons[numero].value() == 0:
                leds.set_pixel(numero, COULEURS[numero])
                leds.show()
                jouer_note(NOTES[numero])
                leds.set_pixel(numero, (0, 0, 0))
                leds.show()

                while boutons[numero].value() == 0:
                    time.sleep_ms(10)
                time.sleep_ms(50)
finally:
    leds.clear()
    leds.show()
    son.deinit()
