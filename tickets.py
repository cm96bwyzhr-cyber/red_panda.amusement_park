class Ticket:

    def __init__(self, name, price):
        self.name = name
        self.price = price

        if price < 0:
            raise ValueError("Price cannot be negative")

    def show_info(self):
        print(f"{self.name} - ${self.price:.2f}")


class GeneralAdmissionTicket(Ticket):

    def __init__(self, name, price, benefits=None):
        super().__init__(name, price)
        self.benefits = benefits or []

    def show_info(self):
        print(f"General Admission Ticket: {self.name} - ${self.price:.2f}")


class UltimatePassTicket(Ticket):

    def __init__(self, name, price, benefits=None):
        super().__init__(name, price)
        self.benefits = benefits or []

    def show_info(self):
        print(
            f"Ultimate Pass Ticket: {self.name} - ${self.price:.2f} "
            f"- All rides included, Free food, and Theater park access"
        )


class VIPTicket(Ticket):

    def __init__(self, name, price, benefits=None):
        super().__init__(name, price)
        self.benefits = benefits or []

    def show_info(self):
        print(f"VIP Ticket: {self.name} - ${self.price:.2f}")


class KidsTicket(Ticket):

    def __init__(self, name, price, age_limit=None):
        super().__init__(name, price)
        self.age_limit = age_limit or "Kids age 8 and under"

    def show_info(self):
        print(
            f"Kids Ticket: {self.name} - ${self.price:.2f} "
            f"- Age: {self.age_limit}"
        )


class SeniorTicket(Ticket):

    def __init__(self, name, price, age_limit=None):
        super().__init__(name, price)
        self.age_limit = age_limit or "Seniors age 65 and older"

    def show_info(self):
        print(
            f"Senior Ticket: {self.name} - ${self.price:.2f} "
            f"- Age: {self.age_limit}"
        )


class RegularTicket(Ticket):
    pass