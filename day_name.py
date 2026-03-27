try:
    n = int(input())
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    if 1 <= n <= 7:
        print(days[n - 1])
    else:
        print("Invalid day number")
except:
    print("Invalid input")
