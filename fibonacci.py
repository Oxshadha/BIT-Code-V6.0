try:
    n = int(input())
    if n < 1 or n > 20:
        print("Invalid input")
    else:
        a, b = 0, 1
        ans = []
        for _ in range(n):
            ans.append(str(a))
            a, b = b, a + b
        print(", ".join(ans))
except:
    print("Invalid input")
