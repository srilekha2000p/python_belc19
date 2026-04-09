from abc import ABC, abstractmethod
class Payment:
    @abstractmethod
    def process_payment(self):
        pass

class CardPayment(Payment):
    def process_payment(self):
        print("Card payment")

class UPIPayment(Payment):
    def process_payment(self):
        print("UPI payment")

class BankPayment(Payment):
    def process_payment(self):
        print("Bank Payment")

class PaymentProcessor:
    # payment should be an object of Payment class or it's child classes because they have process_payment() method in all of them
    def process_payment(self, payment: Payment):
        payment.process_payment()


pp = PaymentProcessor()
# pp.process_payment(CardPayment())
# pp.process_payment(UPIPayment())
# pp.process_payment(BankPayment())
card_payment = CardPayment()
upi_payment = UPIPayment()
bank_payment = BankPayment()
pp.process_payment(card_payment)
pp.process_payment(upi_payment)
pp.process_payment(bank_payment)
# Now we can add any type of payment withotu disturbing any bits of existing code and just adding a new class and object call for new payment type


