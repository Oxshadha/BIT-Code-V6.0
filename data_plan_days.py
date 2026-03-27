try:
    plan, usage = map(float, input().split())

    if plan < 1 or plan > 100:
        print("Invalid plan")
    elif usage < 1 or usage > 2048:
        print("Invalid usage")
    else:
        days = int((plan * 1024) // usage)
        print(f"Your plan will last {days} days")
except:
    print("Invalid input")
