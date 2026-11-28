# definicja klasy Phone opisujacej telefon
class Phone:
    # konstruktor - przyjmuje poziom baterii, czy telefon jest wlaczony i glosnosc
    def __init__(self,battery_level,is_on,volume):
        # zapisanie poziomu baterii
        self.battery_level = battery_level
        # zapisanie, czy telefon jest wlaczony (True/False)
        self.is_on = is_on
        # zapisanie glosnosci
        self.volume = volume

    # metoda wlaczajaca telefon
    def turn_on(self):
        # ustawienie stanu na wlaczony
        self.is_on = True

    # metoda ladujaca baterie o podana wartosc
    def charge(self, amount):
        # dodanie amount do poziomu baterii
        self.battery_level += amount

    # metoda zmieniajaca glosnosc na podstawie liczby wpisanej przez uzytkownika
    def set_volume(self):
        # pobranie liczby z klawiatury (input daje tekst, int zamienia go na liczbe)
        level = int(input("Enter a volume level: "))
        # dodanie wpisanej wartosci do aktualnej glosnosci
        self.volume += level



# funkcja glowna programu
def main():
    # tworzenie telefonu: bateria 45, wlaczony, glosnosc 20
    phone = Phone(
        45,True,20
    )
    # wlaczenie telefonu
    phone.turn_on()
    # naladowanie baterii o 27
    phone.charge(27)
    # zmiana glosnosci o wartosc podana przez uzytkownika
    phone.set_volume()
    # wypisanie stanu telefonu: czy wlaczony, bateria i glosnosc
    print(f'Phone is on: {phone.is_on}, Battery: {phone.battery_level}, Volume: {phone.volume}')



# warunek sprawdza, czy plik jest uruchamiany bezposrednio (a nie importowany)
if __name__ =="__main__":
    # uruchomienie funkcji glownej
    main()
