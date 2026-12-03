import math
import struct
import time
from machine import I2S, Pin
from neopixel import Neopixel


# Frequences des notes
DO = ______
RE = 293.66
MI = ______
FA = 349.23
SOL = ______
LA = 440.00
SI = ______
DO_AIGU = 523.25

# Notes jouees par les boutons 1 a 8
NOTES = [DO, RE, MI, FA, ______, LA, SI, DO_AIGU]

# Broches des boutons 1 a 8
boutons = [
    Pin(16, Pin.IN, Pin.PULL_UP),
    Pin(17, Pin.IN, Pin.PULL_UP),
    Pin(18, Pin.IN, Pin.PULL_UP),
    Pin(19, Pin.IN, Pin.PULL_UP),
    Pin(20, Pin.IN, Pin.PULL_UP),
    Pin(21, Pin.IN, Pin.PULL_UP),
    Pin(22, Pin.IN, Pin.PULL_UP),
    Pin(26, Pin.IN, Pin.PULL_UP),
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
leds = Neopixel(8, 0, 13, "GRB")
leds.brightness(15)
leds.clear()
leds.show()

# Module I2S
son = I2S(0, sck=Pin(______), ws=Pin(______), sd=Pin(______), mode=I2S.TX, bits=16, format=I2S.MONO, rate=22050, ibuf=4000)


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
            # Si le bouton numero est appuye            
            if boutons[numero].value() == ______:
                leds.set_pixel(numero, COULEURS[numero])
                leds.______()
                jouer_note(NOTES[numero])
                leds.set_pixel(numero, (0, 0, 0))
                leds.______()

                # Tant que le bouton est appuye, on attend
                while boutons[numero].value() == ______:
                    time.sleep_ms(10)
                time.sleep_ms(50)
finally:
    leds.clear()
    leds.______()
    son.deinit()
