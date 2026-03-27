try:
    runs, wickets = map(int, input().split())
    o = input().strip()
    total_overs = float(input())

    if not (0 <= runs <= 500 and 0 <= wickets <= 10 and 0 < total_overs <= 50):
        print("Invalid input")
    elif "." in o:
        x, y = o.split(".")
        if not (x.isdigit() and y.isdigit()):
            print("Invalid input")
        else:
            overs = int(x) + int(y) / 6
            if not (0 < overs <= 50) or int(y) > 5:
                print("Invalid input")
            elif wickets == 10:
                print(f"Run Rate: {runs / overs:.2f} | Status: All Out")
            else:
                print(f"Run Rate: {runs / overs:.2f} | Status: In Progress")
    else:
        if not o.isdigit():
            print("Invalid input")
        else:
            overs = int(o)
            if not (0 < overs <= 50):
                print("Invalid input")
            elif wickets == 10:
                print(f"Run Rate: {runs / overs:.2f} | Status: All Out")
            else:
                print(f"Run Rate: {runs / overs:.2f} | Status: In Progress")
except:
    print("Invalid input")
