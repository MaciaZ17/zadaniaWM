# import klasy EBook z pliku ebook.py
from ebook import EBook

# tworzenie e-booka: tytul, autor i 412 stron
book = EBook("Dune", "Frank Herbert", 412)
# otwarcie ksiazki
book.open()
# pokazanie stanu (strona 1)
book.show_status()
# przejscie na nastepna strone
book.next_page()
# przejscie na kolejna strone
book.next_page()
# pokazanie stanu (strona 3)
book.show_status()
# zamkniecie ksiazki
book.close()
# proba przejscia dalej na zamknietej ksiazce - wypisze komunikat
book.next_page()    # nie powinno dzialac - ksiazka zamknieta
