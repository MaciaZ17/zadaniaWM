# class definition
# definicja klasy Book opisujacej ksiazke
class Book():
    # konstruktor - przyjmuje tytul, autora, liczbe stron i cene
    def __init__(self,title,author,pages,price):
        # zapisanie tytulu
        self.title = title
        # zapisanie autora
        self.author = author
        # zapisanie liczby stron
        self.pages = pages
        # aktualna strona, na start pierwsza
        self.current_page = 1
        # czy ksiazka jest otwarta, na start zamknieta (False)
        self.is_open = False
        # zapisanie ceny
        self.price = price

    # metoda otwierajaca ksiazke
    def open(self):
        # ustawienie stanu na otwarta
        self.is_open = True

    # metoda zamykajaca ksiazke
    def close(self):
        # ustawienie stanu na zamknieta
        self.is_open = False

    # metoda zmieniajaca aktualna strone na podana
    def change_page(self,page):
        # zapisanie nowej strony
        self.current_page = page

    # metoda wypisujaca informacje o ksiazce
    def display_info(self):
        # wypisanie tytulu
        print(f"My favourite book is {self.title}.")
        # wypisanie autora
        print(f"Written by {self.author}.")
        # wypisanie liczby stron
        print(f"This book has {self.pages} pages.")
        # wypisanie ceny
        print(f"Price: {self.price}.")
        # sprawdzenie, czy ksiazka jest otwarta
        if self.is_open:
            # gdy otwarta - wypisanie, na ktorej stronie jestesmy
            print(f"I am just reading the book, page {self.current_page}.")
        # w przeciwnym razie (ksiazka zamknieta)
        else:
            # gdy zamknieta - wypisanie, ze przeczytamy pozniej
            print("I am going to read the book later.")


# funkcja glowna programu
def main():
    # object creation based on the Book class
    # tworzenie obiektu ksiazki z tytulem, autorem, liczba stron (223) i cena (48)
    favourite_book = Book(
        "Harry Potter and the Philosopher's Stone",
        "J. K. Rowling", 223,48)

    # object manipulation
    # otwarcie ksiazki
    favourite_book.open()
    # przejscie na strone 15
    favourite_book.change_page(15)
    # wypisanie informacji o ksiazce
    favourite_book.display_info()
    # zamkniecie ksiazki
    favourite_book.close()

# warunek sprawdza, czy plik jest uruchamiany bezposrednio (a nie importowany)
if __name__ =="__main__":
    # uruchomienie funkcji glownej
    main()
