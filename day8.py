from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass
class CardPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} by card")
class CashPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} by cash")
class CryptoPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} by crypto")
class ApplePayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} by apple")

def main():
    payments = [CardPayment(), CashPayment(), CryptoPayment(), ApplePayment()]

    for payment in payments:
        payment.pay(5000)

if __name__ == "__main__":
    main()