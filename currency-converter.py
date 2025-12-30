rates = {
    "USD": {"PHP": 56, "EUR": 0.92, "USD": 1},
    "PHP": {"USD": 0.018, "EUR": 0.016, "PHP": 1},
    "EUR": {"USD": 1.09, "PHP": 61, "EUR": 1}
}

print("Currency Converter")
print("Available currencies: USD, PHP, EUR")

amount = float(input("Enter amount: "))
from_currency = input("From currency: ").upper()
to_currency = input("To currency: ").upper()

if from_currency in rates and to_currency in rates[from_currency]:
    result = amount * rates[from_currency][to_currency]
    print(f"{amount} {from_currency} = {result:.2f} {to_currency}")
else:
    print("Invalid currency selection.")