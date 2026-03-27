try:
    a = input()
    b = input()

    if a.strip() == "" or b.strip() == "":
        print("Invalid input")
    elif any(ch.isdigit() for ch in a + b):
        print("Invalid input")
    else:
        x = "".join(ch.lower() for ch in a if ch.isalpha())
        y = "".join(ch.lower() for ch in b if ch.isalpha())
        if x == "" or y == "":
            print("Invalid input")
        elif sorted(x) == sorted(y):
            print("Anagrams!")
        else:
            print("NOT Anagrams!")
except:
    print("Invalid input")
