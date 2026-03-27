try:
    s = input().strip()
    if s == "":
        print("Invalid input")
    else:
        for ch in ".,!?;:":
            s = s.replace(ch, "")
        words = s.lower().split()
        if not words:
            print("Invalid input")
        else:
            d = {}
            for w in words:
                d[w] = d.get(w, 0) + 1
            for w in sorted(d):
                print(f"{w}:{d[w]}")
except:
    print("Invalid input")
