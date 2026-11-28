# import klasy Thermometer z pliku thermometer.py
from thermometer import Thermometer

# tworzenie obiektu termometru
t = Thermometer()
# wlaczenie termometru
t.turn_on()
# pomiar temperatury (losowa wartosc)
t.measure()
# wypisanie zmierzonej temperatury
t.show_temperature()
# wylaczenie termometru
t.turn_off()
