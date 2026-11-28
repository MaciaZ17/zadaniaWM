# definicja klasy SocialMediaProfile opisujacej profil w mediach spolecznosciowych
class SocialMediaProfile:
    # konstruktor - przyjmuje nazwe uzytkownika
    def __init__(self, username):
        # zapisanie nazwy uzytkownika w obiekcie
        self.username = username
        # pusta lista, w ktorej beda trzymane posty
        self.posts = []

    # metoda dodajaca nowy post
    def add_post(self, content):
        # dopisanie tresci posta na koniec listy postow
        self.posts.append(content)
        # wypisanie informacji, ze uzytkownik dodal post
        print(f"{self.username} added a new post: {content}")

    # metoda wyswietlajaca wszystkie posty uzytkownika
    def display_timeline(self):
        # licznik do numerowania postow, startuje od 0
        count = 0
        # wypisanie nazwy uzytkownika nad postami
        print(self.username)
        # petla przechodzaca po kazdym poscie z listy (i to kolejny post)
        for i in self.posts:
            # zwiekszenie numeru posta o 1
            count += 1
            # wypisanie numeru i tresci posta
            print(f"{count},{i}")
# warunek sprawdza, czy plik jest uruchamiany bezposrednio (a nie importowany)
if __name__ == "__main__":
    # tworzenie profilu uzytkownika johndoe
    profile = SocialMediaProfile('johndoe')
    # dodanie pierwszego posta
    profile.add_post("Hello, world!")
    # dodanie drugiego posta
    profile.add_post("Had a great day at the park!")
    # dodanie trzeciego posta
    profile.add_post("What's up, Natalie? How are you?")
    # wyswietlenie wszystkich postow
    profile.display_timeline()
