try:
    a = input().strip().upper()
    b = input().strip().upper()

    if a == "" or b == "" or not a.isalpha() or not b.isalpha() or len(a) > 1000 or len(b) > 1000:
        print("Invalid input.!")
    else:
        n, m = len(a), len(b)
        dp = [[0] * (m + 1) for _ in range(n + 1)]

        for i in range(1, n + 1):
            for j in range(1, m + 1):
                if a[i - 1] == b[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

        i, j = n, m
        lcs = []
        while i > 0 and j > 0:
            if a[i - 1] == b[j - 1]:
                lcs.append(a[i - 1])
                i -= 1
                j -= 1
            elif dp[i - 1][j] >= dp[i][j - 1]:
                i -= 1
            else:
                j -= 1

        lcs = "".join(reversed(lcs))
        if lcs == "":
            print("LCS Length: 0 | LCS: (none)")
        else:
            print(f"LCS Length: {len(lcs)} | LCS: {lcs}")
except:
    print("Invalid input.!")
