n, m = map(int, input().split())

coins = []
for _ in range(n):
    row = list(map(int, input().split()))
    coins.append(row)

# matrix of max coins in (i,j)
dp =[]
for _ in range(n):
    row = [0] * m
    dp.append(row)

for i in range(n):
    for j in range(m):
        up = dp[i-1][j] if i > 0 else 0
        left = dp[i][j-1] if j > 0 else 0
        dp[i][j] = max(up, left) + coins[i][j]

print(dp[n-1][m-1])