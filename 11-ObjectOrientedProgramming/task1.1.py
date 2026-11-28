# class definition
# definicja klasy Student - szablon, z ktorego tworzymy obiekty studentow
class Student():
    # konstruktor - wywoluje sie automatycznie przy tworzeniu obiektu, self to tworzony obiekt
    def __init__(self):
        # atrybut na imie studenta, na start pusty napis
        self.name = ""
        # atrybut na wiek studenta, na start 0
        self.age = 0
        # atrybut na kierunek studiow, na start pusty napis
        self.major = ""
# funkcja glowna programu
def main():
    # object creation based on the class
    # tworzenie pierwszego obiektu klasy Student
    student1 = Student()
    # tworzenie drugiego obiektu klasy Student
    student2 = Student()
    # tworzenie trzeciego obiektu klasy Student
    student3 = Student()
    # ustawienie imienia pierwszego studenta
    student1.name = "Dominic"
    # ustawienie wieku pierwszego studenta
    student1.age = 19
    # ustawienie kierunku pierwszego studenta
    student1.major = "Computer Science"
    # ustawienie imienia drugiego studenta
    student2.name = "Olivia"
    # ustawienie wieku drugiego studenta
    student2.age = 21
    # ustawienie kierunku drugiego studenta
    student2.major = "Economics"
    # ustawienie imienia trzeciego studenta
    student3.name = "Patric"
    # ustawienie wieku trzeciego studenta
    student3.age = 23
    # ustawienie kierunku trzeciego studenta
    student3.major = "Economics"

    # wypisanie naglowka listy
    print('LIST OF STUDENTS')
    # wypisanie linii oddzielajacej pod naglowkiem
    print('================')
    # wypisanie danych pierwszego studenta (f-string wstawia wartosci atrybutow w miejsce {})
    print(f'{student1.name}, {student1.age} years old, {student1.major}')
    # wypisanie danych drugiego studenta
    print(f'{student2.name}, {student2.age} years old, {student2.major}')
    # wypisanie danych trzeciego studenta
    print(f'{student3.name}, {student3.age} years old, {student3.major}')
# warunek sprawdza, czy plik jest uruchamiany bezposrednio (a nie importowany)
if __name__ == "__main__":
    # uruchomienie funkcji glownej
    main()
