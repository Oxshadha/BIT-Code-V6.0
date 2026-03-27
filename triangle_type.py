try:
    a, b, c = map(int, input().split())

    if a <= 0 or b <= 0 or c <= 0:
        print("Invalid input")
    elif a + b <= c or a + c <= b or b + c <= a:
        print("Not a valid triangle")
    elif a == b == c:
        print("Equilateral Triangle")
    elif a == b or b == c or a == c:
        print("Isosceles Triangle")
    else:
        print("Scalene Triangle")
except:
    print("Invalid input")
