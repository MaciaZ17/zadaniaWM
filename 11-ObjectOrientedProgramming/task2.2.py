# definicja klasy Song opisujacej piosenke
class Song:
   # konstruktor - przyjmuje wykonawce, tytul, album i rok
   def __init__(self,artist, title, album, year):
      # zapisanie wykonawcy
      self.artist = artist
      # zapisanie tytulu
      self.title = title
      # zapisanie albumu
      self.album = album
      # zapisanie roku wydania
      self.year = year



   # metoda specjalna __str__ - okresla, jaki tekst pokaze print(obiekt)
   def __str__(self):
      # zwraca opis piosenki, \n przechodzi do nowej linii, spacje wyrownuja kolumny
      return f"Performer: {self.artist}\nTitle:     {self.title}\nAlbum:     {self.album}\nYear:      {self.year}"





# tworzenie pierwszej piosenki
song1 = Song("Ed Sheeran", "Hearts Don't Break Around Here", "Divide", 2017)
# tworzenie drugiej piosenki
song2 = Song("Queen", "Bohemian Rhapsody", "A Night at the Opera", 1975)

# wypisanie pierwszej piosenki (print uzywa metody __str__)
print(song1)
# pusta linia miedzy piosenkami
print()
# wypisanie drugiej piosenki
print(song2)
