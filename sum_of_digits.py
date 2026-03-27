try:
    n = int(input())
    if n < 0 or n > 999999999:
        print("Invalid input")
    else:
        print(f"Sum of digits: {sum(map(int, str(n)))}")
except:
    print("Invalid input")
