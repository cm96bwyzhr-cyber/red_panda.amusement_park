class Ticket:

    def __init__(self, name, price,):
        self.name = name
        self.price = price

        if price < 0:
            raise ValueError("Price cannot be negative")
    def show_info(self):
        print(f"{self.name} - ${self.price:.2f}")

class GeneralAdmissionTicket(Ticket):

    def show_info(self):
        print(f"General Admission Ticket: {self.name} - ${self.price:.2f}")

    
class UltimatePassTicket(Ticket):

    def show_info(self):
        print(f"Ultimate Pass Ticket: {self.name} -${self.price:.2f} - "All rides included, Free food, and Theater park access")    

class VIPTicket(Ticket):

    def show_info(self):
        print(f"VIP Ticket: {self.name} - ${self.price:.2f}")

class KidsTicket(Ticket):

    def__init__(self, name, price, age_limit,):
        super().__init__(name, price,)
        self.age_limit = age_limit or "KIds age 8 and under"

    def show_info(self):
        print(f"Kids Ticket: {self.name} -${Self.price:.2f} - Age: {self.age_limit} ")

class SeniorTicket(Ticket):

    def __init__(self, name, price, age_limit):
        super().__init__(name, price)
        self.age_limit = age_limit or "Seniors age 65 and older"

    def show_info(self):
        print(f"Senior Ticket: {self.name} - ${self.price:.2f} - Age: {self.age_limit}")

class RegularTicket(Ticket):
    pass
