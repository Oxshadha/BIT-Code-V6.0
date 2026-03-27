try:
    u = int(input())

    if u <= 0:
        print("Invalid usage")
    else:
        bill = 200
        if u <= 10:
            bill += u * 20
        elif u <= 20:
            bill += 10 * 20 + (u - 10) * 35
        elif u <= 30:
            bill += 10 * 20 + 10 * 35 + (u - 20) * 55
        else:
            bill += 10 * 20 + 10 * 35 + 10 * 55 + (u - 30) * 75
        print(f"Water Bill: Rs.{bill}/=")
except:
    print("Invalid input")
