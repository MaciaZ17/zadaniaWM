# tv_show.py file
# import klasy TV z pliku tv.py
from tv import TV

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
