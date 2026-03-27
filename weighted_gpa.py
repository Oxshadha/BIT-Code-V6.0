try:
    n = int(input())
    if n < 1 or n > 10:
        print("Invalid input")
    else:
        p = {"A": 4.0, "B+": 3.5, "B": 3.0, "C+": 2.5, "C": 2.0, "D": 1.0, "F": 0.0}
        total_points = 0
        total_credits = 0

        ok = True
        for _ in range(n):
            g, c = input().split()
            c = int(c)

            if g not in p:
                print("Invalid grade")
                ok = False
                break
            if c < 1 or c > 4:
                print("Invalid input")
                ok = False
                break

            total_points += p[g] * c
            total_credits += c

        if ok:
            gpa = total_points / total_credits
            if gpa >= 3.70:
                cls = "First Class"
            elif gpa >= 3.30:
                cls = "Second Upper"
            elif gpa >= 2.70:
                cls = "Second Lower"
            elif gpa >= 2.00:
                cls = "Pass"
            else:
                cls = "Fail"

            print(f"GPA: {gpa:.2f} | Class: {cls}")
except:
    print("Invalid input")
