from ticket import GeneralAdmissionTicket, KidsTicket, RegularTicket, VIPTicket, SeniorTicket, UltimatePassTicket

from name import AmusementPark

def main():
    park = AmuesementPark ("Red Panda Amuesement Park")

    regular_ticket = RegularTicket ("Regular Ticket", 20.00)
    general_ticket = GeneralAdmissionTicket ("General Admission Ticket", 20.00, ["Entry Fee"])
    vip_ticket = VIPTicket ("VIP Ticket", 80.00, ["Priority Access", "Free drinks",])
    kids_ticket = KidsTicket ("Kids Ticket", 10.00, ["8 and under"])
    senior_ticket = SeniorTicket ("Senior Ticket", 10.00, ["65 and older"])
    ultimate_pass_ticket = UltimatePassTicket ("Ultimate Pass Ticket", 269.00, ["All rides included", "Free food", "Theater park access"])



while True:
    print("\nWelcome to the Red Panda Amusement Park Ticketing System!")
    print("1. Add Ticket to Cart")
    print("2. Show Tickets in Cart")
    print("3. Calculate Total")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        print("\nSelect a ticket type:")
        print("1. Regular Ticket - $20.00")
        print("2. General Admission Ticket - $20.00")
        print("3. VIP Ticket - $80.00")
        print("4. Kids Ticket - $10.00")
        print("5. Senior Ticket - $10.00")
        print("6. Ultimate Pass Ticket - $269.00")

        ticket_choice = input("Enter your choice (1-6): ")
        quantity = int(input("Enter the quantity: "))

        if ticket_choice == "1":
            park.add_ticket(regular_ticket, quantity)
        elif ticket_choice == "2":
            park.add_ticket(general_ticket, quantity)
        elif ticket_choice == "3":
            park.add_ticket(vip_ticket, quantity)
        elif ticket_choice == "4":
            park.add_ticket(kids_ticket, quantity)
        elif ticket_choice == "5":
            park.add_ticket(senior_ticket, quantity)
        elif ticket_choice == "6":
            park.add_ticket(ultimate_pass_ticket, quantity)
        else:
            print("Invalid choice.")

    elif choice == "2":
        park.show_tickets()

    elif choice == "3":
        total = park.calculate_total() + general_ticket.price
        print("=" * 50)
        print(f"Total amount: ${total:.2f}")
        try:
            pay = input("Press enter to pay or type 'Cancel': ")
             
        except ValuleError:
            pay = ""
        if pay.lower() == "cancel":
            print("Payment Cancelled. Returning to main menu.")
            continue
        
        checkout_total = park.calculate_total () + general_ticket.price
        print("=" * 50)
        print(f"       PAYMENT COMPLETE")
        print("=" * 50)

        print(f"Amount paid: ${checkout_total}")
        print("Thank you for visiting Red Panda Amusement Park!")
        print("=" * 50)
        break

    elif choice == "4":
        print("Thank you for visiting the Red Panda Amusement Park!")
        break

    else:
        print("Invalid choice. Please try again.")

if __name__ == "__main__":
   main() 