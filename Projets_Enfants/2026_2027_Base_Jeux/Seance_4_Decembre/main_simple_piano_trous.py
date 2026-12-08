import math
import struct
import time
from machine import ___, ___
from neopixel import ___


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

# Broches des boutons 1 a 8 sur les GPIOs 15 a 22
boutons = [
    Pin(__________, Pin.IN, Pin.PULL_UP),
    Pin(__________, Pin.IN, Pin.PULL_UP),
    Pin(__________, Pin.IN, Pin.PULL_UP),
    Pin(18, Pin.IN, Pin.PULL_UP),
    Pin(__________, Pin.IN, Pin.PULL_UP),
    Pin(__________, Pin.IN, Pin.PULL_UP),
    Pin(__________, Pin.IN, Pin.PULL_UP),
    Pin(22, Pin.IN, Pin.PULL_UP),
]

# Couleurs des LEDs 1 a 8
COULEURS = [
    (___, ___, ___), #Rouge
    (___, ___, ___), #Rouge
    (0, 0, 255), #Bleu
    (0, 0, 255), #Bleu
    (___, ___, ___), #Vert
    (___, ___, ___), #Vert
    (255, 255, 0), #Jaune
    (255, 255, 0), #Jaune
]

# Ruban de 8 LEDs NeoPixel sur le GPIO 14
leds = Neopixel(___, 0, ___, "GRB")
leds.brightness(15)
leds.clear()
leds.show()

# Module I2S, SCK=GPIO8, WS=GPIO9 et SD=GPIO7, format MONO
son = I2S(0, sck=Pin(___), ws=Pin(___), sd=Pin(___), mode=I2S.TX, bits=16, format=___, rate=22050, ibuf=4000)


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
            if boutons[numero].value() == ___: #Bouton appuyé
                leds.set_pixel(numero, COULEURS[numero])
                leds.show()
                jouer_note(NOTES[numero])
                leds.set_pixel(numero, (0, 0, 0))
                leds.show()

                while boutons[numero].value() == ___: #Bouton appuyé
                    time.sleep_ms(10)
                time.sleep_ms(50)
finally:
    leds.___() #On eteint toutes les leds
    leds.show()
    son.deinit()
