try:
    amount = float(input())
    code = input().strip()

    if amount <= 0:
        print("Invalid amount")
    elif code == "USD":
        print(f"{amount:g} LKR = {amount / 320:.2f} USD")
    elif code == "EUR":
        print(f"{amount:g} LKR = {amount / 345:.2f} EUR")
    elif code == "GBP":
        print(f"{amount:g} LKR = {amount / 405:.2f} GBP")
    elif code == "AUD":
        print(f"{amount:g} LKR = {amount / 210:.2f} AUD")
    else:
        print("Invalid currency code")
except:
    print("Invalid input")
