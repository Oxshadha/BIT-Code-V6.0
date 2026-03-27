try:
    n = int(input())
    if n < 1 or n > 20:
        print("Invalid input")
    else:
        total = 0
        ok = True

        for _ in range(n):
            name, q, p = input().split()
            q = int(q)
            p = float(p)
            if q <= 0 or p <= 0:
                print("Invalid input")
                ok = False
                break
            total += q * p

        if ok:
            loyalty = input().strip()
            disc = 0

            if loyalty == "YES":
                if total >= 15000:
                    disc = 15
                elif total >= 8000:
                    disc = 10
                elif total >= 3000:
                    disc = 5
            elif loyalty != "NO":
                print("Invalid input")
                ok = False

            if ok:
                final = total - total * disc / 100
                print(f"Total: Rs.{final:.0f}/= ({disc}% disc)")
except:
    print("Invalid input")
