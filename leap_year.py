try:
    y = int(input())
    if y < 1 or y > 9999:
        print("Invalid year")
    elif (y % 4 == 0 and y % 100 != 0) or y % 400 == 0:
        print(f"{y} is a Leap Year")
    else:
        print(f"{y} is not a Leap Year")
except:
    print("Invalid input")
