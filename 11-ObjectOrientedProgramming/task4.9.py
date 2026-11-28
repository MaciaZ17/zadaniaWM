# import klasy C z pliku employee_c.py
from employee_c import C

# tworzenie pracownika: imie, nazwisko, wiek 17, staz 7
e1 = C("Anna", "May", 17, 7)
# wypisanie pracownika (print uzywa __str__) - niepelnoletni, wiec male litery: maya7
print(e1)

# tworzenie pracownika: imie, nazwisko, wiek 21, staz 4
e2 = C("George", "Brown", 21, 4)
# wypisanie pracownika - pelnoletni, wiec wielkie litery: BROWNG4
print(e2)
