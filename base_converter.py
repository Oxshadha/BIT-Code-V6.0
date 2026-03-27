try:
    n = int(input())
    base = input().strip()

    if n < 0 or n > 1000000:
        print("Invalid number")
    elif base == "BIN":
        print(f"BIN: {bin(n)[2:]}")
    elif base == "OCT":
        print(f"OCT: {oct(n)[2:]}")
    elif base == "HEX":
        print(f"HEX: {hex(n)[2:].upper()}")
    elif base == "ALL":
        print(f"BIN: {bin(n)[2:]} | OCT: {oct(n)[2:]} | HEX: {hex(n)[2:].upper()}")
    else:
        print("Invalid base")
except:
    print("Invalid input")
