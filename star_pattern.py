try:
    n = int(input())
    if n < 1 or n > 20:
        print("Invalid input.!")
    else:
        for i in range(1, n + 1):
            print("*" * i)
except:
    print("Invalid input.!")
