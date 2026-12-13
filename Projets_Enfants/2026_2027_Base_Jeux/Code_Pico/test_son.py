import math
import struct
import time
from machine import I2S, Pin
from constantes import PIN_SON_I2S_SCK, PIN_SON_I2S_WS, PIN_SON_I2S_SD


# FREQUENCES DES NOTES
DO = 261.63
RE = 293.66
MI = 329.63
FA = 349.23
SOL = 392.00
LA = 440.00
SI = 493.88
DO_AIGU = 523.25

# PROGRAMME MUSICAL : ajoute, retire ou deplace les notes pour creer une melodie
NOTES = [DO, RE, MI, FA, SOL, LA, SI, DO_AIGU]


# La fonction ci-dessous transforme une frequence en son pour le module I2S.
def jouer_note(frequence):
    frequence_echantillonnage = 22050
    nombre_echantillons = 6615
    volume = 8000
    son_a_jouer = bytearray(nombre_echantillons * 2)
    angle = 0
    pas_angle = 2 * math.pi * frequence / frequence_echantillonnage

    for numero in range(nombre_echantillons):
        valeur = int(volume * math.sin(angle))
        struct.pack_into("<h", son_a_jouer, numero * 2, valeur)
        angle += pas_angle

    son.write(son_a_jouer)
    time.sleep_ms(100)


# Connexion au module I2S
son = I2S(0, sck=Pin(PIN_SON_I2S_SCK), ws=Pin(PIN_SON_I2S_WS), sd=Pin(PIN_SON_I2S_SD), mode=I2S.TX,
          bits=16, format=I2S.MONO, rate=22050, ibuf=4000)

try:
    for note in NOTES:
        jouer_note(note)
finally:
    son.deinit()
