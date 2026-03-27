try:
    s = input()
    if s == "":
        print("Invalid input")
    else:
        t = s.replace(" ", "").lower()
        if t == t[::-1]:
            print("YES, it is a palindrome")
        else:
            print("NO, it is not a palindrome")
except:
    print("Invalid input")
