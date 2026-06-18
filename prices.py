import json

class Prices:
    def __init__(self, filename):
        with open(filename, "r", encoding="UTF-8") as jf:
            self.tickets_prices = json.load(jf)

    def get_price(self, discount, ticket_type, validity):
        return self.tickets_prices[discount][ticket_type][validity]

    def __str__(self):
        return json.dumps(self.tickets_prices, indent=4, ensure_ascii=False)