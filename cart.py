class Cart:

    def__init__(self, name):
    self.name = name
    self.tickets = []

    def add_ticket(self, ticket, quantity=1):
        for _ in range(quantity):
            self.tickets.append(ticket)

    def show_tickets(self):
        if not self.tickets:
            print("THere are no ticketrs in the cart.")
            return
        print("\n Tickets in the cart.")
        for index, ticket in enumerate(self.tickets, start=1):
            print(f"{index}. {ticket.name} -${ticket.price:.2f}")

    def calculate_total(self):
        return sum(ticket.price for ticket in self.tickets)

