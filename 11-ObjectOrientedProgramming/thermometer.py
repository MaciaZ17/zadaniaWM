# import modulu random do losowania liczb
import random

# definicja klasy Thermometer opisujacej termometr
class Thermometer:
    # konstruktor - ustawia stan poczatkowy termometru
    def __init__(self):
        # termometr na start jest wylaczony
        self.is_on = False
        # zmierzona temperatura, na start 0
        self.temperature = 0

    # metoda wlaczajaca termometr
    def turn_on(self):
        # ustawienie stanu na wlaczony
        self.is_on = True

    # metoda wylaczajaca termometr
    def turn_off(self):
        # ustawienie stanu na wylaczony
        self.is_on = False

    # metoda wykonujaca pomiar temperatury
    def measure(self):
        # losowanie temperatury od 34.0 do 42.0 i zaokraglenie do 1 miejsca po przecinku
        self.temperature = round(random.uniform(34.0, 42.0), 1)

    # metoda wypisujaca temperature z opisem
    def show_temperature(self):
        # podstawowy komunikat z temperatura
        message = f'Temperature: {self.temperature}C'
        # od 41 stopni temperatura krytyczna
        if self.temperature >= 41.0:
            # dopisanie ostrzezenia o krytycznej temperaturze
            message += ' (CRITICAL TEMPERATURE!!)'
        # od 37 stopni (ale ponizej 41) goraczka
        elif self.temperature >= 37:
            # dopisanie informacji o goraczce
            message += ' (fever)'
        # wypisanie gotowego komunikatu
        print(message)


