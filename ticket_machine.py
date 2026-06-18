# Import bibliotek
import json
import time

# Import klas
from cart import Cart
from prices import Prices
from menu import Menu
from payment import Payment
from ticket import Ticket

# Stałe
ERROR = "Nieprawidłowa opcja. Spróbuj ponownie."

class TicketMachine:
    def __init__(self, prices="prices.json"):
        self.prices = Prices(prices)
        self.cart = Cart()

    def choose_ticket(self):
        ticket = {}

        def choose_discount():
            while True:
                discount_menu = Menu(["normalny", "ulgowy", "powrót", "koniec"])
                discount_menu.display()
                discount = discount_menu.select_option(discount_menu.choose_option())
                match discount:
                    case "normalny" | "ulgowy":
                        ticket["discount"] = discount
                        return
                    case "powrót":
                        self.main()
                    case "koniec":
                        self.end_machine()
                    case _:
                        print(ERROR)


        def choose_validity_from_map(options):
            while True:
                validity_menu = Menu(options + ["powrót", "koniec"])
                validity_menu.display()
                validity_choice = validity_menu.select_option(validity_menu.choose_option())
                match validity_choice:
                    case validity if validity in options:
                        ticket["validity"] = validity
                        return
                    case "powrót":
                        self.main() 
                    case "koniec":
                        self.end_machine()
                    case _:
                        print(ERROR)

        def choose_type():
            while True:
                type_menu = Menu(["okresowy", "czasowy", "jednorazowy", "powrót", "koniec"])
                type_menu.display() 
                type_choice = type_menu.select_option(type_menu.choose_option())
                match type_choice:
                    case "okresowy":
                        ticket["type"] = "okresowy"
                        choose_validity_from_map(["półroczny", "miesięczny", "tygodniowy", "jednodniowy"])
                        return
                    case "czasowy":
                        ticket["type"] = "czasowy"
                        choose_validity_from_map(["60 - minutowy", "30 - minutowy", "10 - minutowy"])
                        return
                    case "jednorazowy":
                        ticket["type"] = "jednorazowy"
                        choose_validity_from_map(["miejski", "aglomeracyjny"])
                        return
                    case "powrót":
                        self.main()
                    case "koniec":
                        self.end_machine()
                    case _:
                        print(ERROR)

        choose_discount()
        choose_type()
        ticket["price"] = self.prices.get_price(ticket["discount"], ticket["type"], ticket["validity"])
        ticket_obj = Ticket(ticket["discount"], ticket["type"], ticket["validity"], ticket["price"])
        return ticket_obj

    def end_machine(self):
        choice = input("Czy na pewno chcesz porzucić koszyk (t - tak)? ")[0]
        if choice == "t":
            exit()
        else: self.main()

    def main(self):
        while True:
            main_menu = Menu(["Dodaj bilet", "Pokaż koszyk", "Zapłać", "Zakończ program"])
            main_menu.display()
            choice = main_menu.select_option(main_menu.choose_option())
            match choice:
                case "Dodaj bilet":
                    self.cart.add_ticket(self.choose_ticket())
                case "Pokaż koszyk":
                    self.cart.display_cart()
                case "Zapłać":
                    payment = Payment(self)
                    payment.register_payment()
                    self.main()
                case "Zakończ program":
                    self.end_machine()
                case _:
                    print(ERROR)


ticket_machine = TicketMachine()
ticket_machine.main()