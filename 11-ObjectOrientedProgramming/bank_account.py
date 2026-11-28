# definicja klasy BankAccount opisujacej konto bankowe
class BankAccount:
    # konstruktor - przyjmuje numer konta
    def __init__ (self, account_number):
        # saldo konta, na start 0
        self.balance = 0
        # zapisanie numeru konta
        self.account_number = account_number

    # metoda wypisujaca numer konta i saldo
    def show_balance(self):
        # wypisanie numeru konta
        print(f"Bank Account No: {self.account_number}")
        # wypisanie salda z 2 miejscami po przecinku (:.2f), kropka zamieniona na przecinek
        print(f"Balance: PLN {self.balance:.2f}".replace(".", ","))

    # metoda wplacajaca pieniadze na konto
    def deposit(self, amount):
        # dodanie kwoty do salda
        self.balance += amount

    # metoda wyplacajaca pieniadze z konta
    def withdraw(self, amount):
        # sprawdzenie, czy na koncie jest mniej pieniedzy niz chcemy wyplacic
        if self.balance < amount:
            # wypisanie komunikatu o braku srodkow
            print("Insufficient funds on the account")
        # gdy pieniedzy wystarcza
        else:
            # odjecie kwoty od salda
            self.balance -= amount


