###
# Square class with area and perimeter methods
#
# definicja klasy Square opisujacej kwadrat
class Square:
    # konstruktor - przyjmuje dlugosc boku a przy tworzeniu obiektu
    def __init__(self, a):
        # zapisanie dlugosci boku w atrybucie obiektu
        self.a = a
    # metoda liczaca pole kwadratu
    def area(self):
        # zwraca pole: bok razy bok
        return self.a * self.a
    # metoda liczaca obwod kwadratu
    def perimeter(self):            # nowa metoda
        # zwraca obwod: 4 razy bok
        return self.a * 4

# tworzenie kwadratu o boku 4
square1 = Square(4)
# tworzenie kwadratu o boku 6
square2 = Square(6)

# wypisanie opisu pierwszego kwadratu
print('Square with side 4:')
# wypisanie pola i obwodu pierwszego kwadratu (wywolanie metod area i perimeter)
print(f'Area is {square1.area()}, Perimeter is {square1.perimeter()}.')
# wypisanie opisu drugiego kwadratu
print('Square with side 6:')
# wypisanie pola i obwodu drugiego kwadratu
print(f'Area is {square2.area()}, Perimeter is {square2.perimeter()}.')
