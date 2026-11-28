# tv.py file
# definicja klasy TV opisujacej telewizor
class TV:
    # konstruktor - ustawia stan poczatkowy telewizora
    def __init__(self):
        # telewizor na start jest wylaczony
        self.is_on = False
        # numer aktualnego kanalu, na start 1
        self.channel_no = 1
        # lista nazw kanalow, na start pusta
        self.channels = []
        # glosnosc, na start 0
        self.volume = 0

    # metoda wylaczajaca telewizor
    def turn_off(self):
        # ustawienie stanu na wylaczony
        self.is_on = False

    # metoda wlaczajaca telewizor
    def turn_on(self):
        # ustawienie stanu na wlaczony
        self.is_on = True

    # metoda zmieniajaca kanal na podany numer
    def set_channel(self,new_channel_no):
        # zapisanie nowego numeru kanalu
        self.channel_no = new_channel_no

    # metoda ustawiajaca liste kanalow
    def set_channels(self, channels_list):
        # zapisanie podanej listy kanalow w obiekcie
        self.channels = channels_list

    # metoda podglasniajaca o 1
    def volume_up(self):
        # podglasnia tylko, gdy glosnosc jest mniejsza niz 10 (10 to maksimum)
        if self.volume < 10:
            # zwiekszenie glosnosci o 1
            self.volume += 1

    # metoda sciszajaca o 1
    def volume_down(self):
        # scisza tylko, gdy glosnosc jest wieksza niz 0 (0 to minimum)
        if self.volume > 0:
            # zmniejszenie glosnosci o 1
            self.volume -= 1

    # metoda wypisujaca liste kanalow z numerami
    def show_channels(self):
        # wypisanie naglowka listy
        print('Channel list:')
        # licznik do numerowania kanalow
        count = 0
        # petla po kazdym kanale z listy
        for channel in self.channels:
            # zwiekszenie numeru o 1
            count += 1
            # wypisanie numeru i nazwy kanalu
            print(f"{count}. {channel}")

    # metoda wypisujaca stan telewizora
    def show_status(self):
        # sprawdzenie, czy telewizor jest wlaczony
        if self.is_on:
            # sprawdzenie, czy kanal o tym numerze jest na liscie
            if self.channel_no <= len(self.channels):
                # pobranie nazwy kanalu (indeksy listy licza sie od 0, wiec odejmujemy 1)
                name = self.channels[self.channel_no - 1]
                # wypisanie stanu z numerem i nazwa kanalu oraz glosnoscia
                print(f"TV is on, channel {self.channel_no} ({name}), volume {self.volume}")
            # gdy kanalu nie ma na liscie
            else:
                # wypisanie stanu bez nazwy kanalu
                print(f"TV is on, channel {self.channel_no}, volume {self.volume}")
        # gdy telewizor jest wylaczony
        else:
            # wypisanie, ze telewizor jest wylaczony
            print("TV is off")

# tv_show.py file

# funkcja glowna programu
def main():
    # tworzenie obiektu telewizora
    my_tv = TV()
    # pokazanie stanu (telewizor wylaczony)
    my_tv.show_status()
    # wlaczenie telewizora
    my_tv.turn_on()
    # pokazanie stanu po wlaczeniu
    my_tv.show_status()
    # pokazanie listy kanalow (na razie pusta)
    my_tv.show_channels()
    # ustawienie listy 6 kanalow
    my_tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery"])
    # pokazanie listy kanalow
    my_tv.show_channels()
    # pokazanie stanu (kanal 1 ma juz nazwe)
    my_tv.show_status()

    # ustawienie nowej listy 7 kanalow
    my_tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery", "TVP Info"])
    # przelaczenie na kanal 4
    my_tv.set_channel(4)
    # pokazanie stanu na kanale 4
    my_tv.show_status()
    # przelaczenie na kanal 7
    my_tv.set_channel(7)
    # pokazanie stanu na kanale 7
    my_tv.show_status()
    # przelaczenie na kanal 10, ktorego nie ma na liscie
    my_tv.set_channel(10)        # poza zakresem - brak nazwy
    # pokazanie stanu na kanale 10
    my_tv.show_status()

    # petla wykonujaca sie 12 razy
    for i in range(12):           # 12x volume_up, zeby sprawdzic limit 10
        # podglosnienie o 1 (zatrzyma sie na 10)
        my_tv.volume_up()
    # pokazanie stanu z glosnoscia 10
    my_tv.show_status()
    # sciszenie o 1
    my_tv.volume_down()
    # pokazanie stanu z glosnoscia 9
    my_tv.show_status()

    # wylaczenie telewizora
    my_tv.turn_off()
    # pokazanie stanu (telewizor wylaczony)
    my_tv.show_status()

# warunek sprawdza, czy plik jest uruchamiany bezposrednio (a nie importowany)
if __name__ == "__main__":
   # uruchomienie funkcji glownej
   main()
