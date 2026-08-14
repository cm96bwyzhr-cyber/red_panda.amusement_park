from cart inport Cart


class AmusementPark:
    def__init__(self, name):
        self.name = name
        self.cart = Cart(name)
    
    def add_ticket(self, ticket, quantity=1):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")
            self.cart.add_ticket(ticket, quantity)

    def show_tickets(self):
    self.cart.show_tickets()

    def calculate_total(self):
        return self.cart.calculate_total()
