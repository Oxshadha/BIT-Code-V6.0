try:
    r, c = map(int, input().split())

    if r == 0 or c == 0 or not (1 <= r <= 50 and 1 <= c <= 50):
        print("Invalid input")
    else:
        g = []
        ok = True
        for _ in range(r):
            row = input().split()
            if len(row) != c or any(x not in ("0", "1") for x in row):
                print("Invalid grid")
                ok = False
                break
            g.append(row)

        if ok:
            def dfs(i, j):
                if i < 0 or i >= r or j < 0 or j >= c or g[i][j] != "1":
                    return
                g[i][j] = "0"
                dfs(i + 1, j)
                dfs(i - 1, j)
                dfs(i, j + 1)
                dfs(i, j - 1)

            cnt = 0
            for i in range(r):
                for j in range(c):
                    if g[i][j] == "1":
                        cnt += 1
                        dfs(i, j)

            print(f"Number of islands: {cnt}")
except:
    print("Invalid input")
