import time
from cart import Cart
from menu import Menu
# from ticket_machine import TicketMachine

class Payment:
    def __init__(self, machine):
        self.ticket_machine = machine
        self.cart = machine.cart
        self.amount = self.cart.get_cart_value()

    def register_payment(self):
        if not self.cart:
            print("W koszykiu nie ma jeszcze żadnych biletów.")
        else:
            print(self.cart.display_cart_value())
            while True:
                payment_menu = Menu(["Karta", "Gotówka", "BLIK", "Powrót"])
                payment_menu.display()
                payment_method = payment_menu.select_option(payment_menu.choose_option())
                match payment_method:
                    case "Karta": 
                        self.pay_by_card()
                        break
                    case "BLIK": 
                        self.pay_by_blik()
                        break
                    case "Gotówka": 
                        self.pay_by_cash()
                        break
                    case "Powrót":
                        self.ticket_machine.main()
                    case _: 
                        print("Nieprawidłowa opcja. Spróbuj ponownie.")
                
            print("Drukowanie biletów ...")
            time.sleep(len(self.cart.items))
            print("Dziękujemy za skorzystanie z automatu biletowego. Zapraszamy ponownie!")
            self.cart.clear_cart()
            exit()

    def pay_by_card(self):
        input("Proszę zbliżyć kartę ...")

    def pay_by_cash(self):
        paid = 0
        while paid < self.amount:
            print(f"Kwota do zapłaty: {(self.amount - paid):5.2f} zł.")
            paid += float(input("Wrzuć pieniądze: "))
            if paid > self.amount:
                print(f"Reszta: {(paid - self.amount):5.2f} zł.")

    def pay_by_blik(self):
        blik = input("Podaj kod BLIK: ")
        if len(blik) != 6 or not blik.isdigit(): 
            print("Płatność nie powiodła się, spróbuj ponownie")
            self.register_payment()