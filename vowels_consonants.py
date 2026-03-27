try:
    s = input()
    if s == "":
        print("Invalid input")
    else:
        v = 0
        c = 0
        for ch in s.lower():
            if ch.isalpha():
                if ch in "aeiou":
                    v += 1
                else:
                    c += 1
        print(f"Vowels: {v}  |  Consonants: {c}")
except:
    print("Invalid input")
