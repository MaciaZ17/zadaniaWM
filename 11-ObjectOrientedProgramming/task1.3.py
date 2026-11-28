# definicja klasy TaxiRide opisujacej jeden kurs taksowka
class TaxiRide:
    # konstruktor - przyjmuje stawke za kilometr
    def __init__(self, rate_per_km):
        # zapisanie stawki za km w atrybucie obiektu
        self.rate_per_km = rate_per_km # value in € (e.g. €2)
        # przejechany dystans, na start 0
        self.distance = 0
        # oplata za kurs, na start 0
        self.fare = 0

    # metoda liczaca oplate za podany dystans
    def calculate_fare(self, distance):
        # zapisanie dystansu w obiekcie
        self.distance = distance
        # oplata = dystans razy stawka za km
        self.fare = self.distance * self.rate_per_km

    # metoda wypisujaca paragon za kurs
    def print_receipt(self):               # nowa metoda
        # wypisanie tytulu paragonu
        print('TAXI RECEIPT')
        # wypisanie przejechanego dystansu
        print(f'Distance: {self.distance} km')
        # wypisanie stawki za km
        print(f'Rate: €{self.rate_per_km}/km')
        # wypisanie oplaty
        print(f'Fare: €{self.fare}')
        # pusta linia oddzielajaca paragony
        print()


# funkcja glowna programu
def main():
    # tworzenie pierwszego kursu ze stawka 2 euro za km
    ride1 = TaxiRide(2)
    # obliczenie oplaty za 10 km
    ride1.calculate_fare(10)
    # wypisanie paragonu pierwszego kursu
    ride1.print_receipt()

    # tworzenie drugiego kursu ze stawka 3 euro za km
    ride2 = TaxiRide(3)
    # obliczenie oplaty za 5 km
    ride2.calculate_fare(5)
    # wypisanie paragonu drugiego kursu
    ride2.print_receipt()

# warunek sprawdza, czy plik jest uruchamiany bezposrednio (a nie importowany)
if __name__ == "__main__":
    # uruchomienie funkcji glownej
    main()
