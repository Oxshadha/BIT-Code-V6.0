try:
    a = input().split()
    b = input().split()

    total = int(a[0])
    present = int(b[0])

    if total < 1 or total > 365 or present < 0:
        print("Invalid input")
    elif present > total:
        print("Invalid data")
    else:
        pct = present * 100 / total
        if pct >= 75:
            print(f"{pct:.2f}% | Eligible")
        else:
            print(f"{pct:.2f}% | Need more days")
except:
    print("Invalid input")
