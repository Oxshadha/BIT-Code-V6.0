try:
    s = input().strip()

    if s == "" or not s.isalpha():
        print("Invalid input")
    else:
        r = ""
        c = 1
        for i in range(1, len(s)):
            if s[i] == s[i - 1]:
                c += 1
            else:
                r += s[i - 1] + str(c)
                c = 1
        r += s[-1] + str(c)
        print(r if len(r) < len(s) else s)
except:
    print("Invalid input")

