import random

class CreditCardPayment:
    def pay(self, amount):
        print("Credit Card:", amount)

class BankTransferPayment:
    def pay(self, amount):
        print("Bank Transfer:", amount)

class DigitalWalletPayment:
    def pay(self, amount):
        print("Digital Wallet:", amount)
        
amount = random.randint(100, 1000)        
print("Your due amount is", amount)
payment_method = input("Enter payment method (credit, bank, wallet): ").strip().lower()



if payment_method == "credit":
    credit_card = CreditCardPayment()
    credit_card.pay(amount)
elif payment_method == "bank":
    bank_transfer = BankTransferPayment()
    bank_transfer.pay(amount)
elif payment_method == "wallet":
    digital_wallet = DigitalWalletPayment()
    digital_wallet.pay(amount)
else:
    print("Invalid payment method.")
