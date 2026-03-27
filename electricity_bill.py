try:
    s = input().strip()
    if not s.lstrip("+-").isdigit():
        print("Invalid input")
    else:
        u = int(s)
        if u <= 0:
            print("Invalid units")
        else:
            bill = 350
            bill += min(u, 60) * 5
            if u > 60:
                bill += min(u - 60, 60) * 10
            if u > 120:
                bill += min(u - 120, 80) * 25
            if u > 200:
                bill += (u - 200) * 40
            print(f"Total Bill: Rs.{bill}/=")
except:
    print("Invalid input")
