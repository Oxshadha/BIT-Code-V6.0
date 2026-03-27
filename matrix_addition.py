try:
    r, c = map(int, input().split())

    if not (1 <= r <= 5 and 1 <= c <= 5):
        print("Invalid dimensions")
    else:
        a = []
        b = []
        ok = True

        for _ in range(r):
            row = list(map(int, input().split()))
            if len(row) != c or any(x < -100 or x > 100 for x in row):
                ok = False
                break
            a.append(row)

        if ok:
            for _ in range(r):
                row = list(map(int, input().split()))
                if len(row) != c or any(x < -100 or x > 100 for x in row):
                    ok = False
                    break
                b.append(row)

        if ok:
            for i in range(r):
                print(*[a[i][j] + b[i][j] for j in range(c)])
        else:
            print("Invalid input")
except:
    print("Invalid input")
