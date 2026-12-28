# Question 160: Find the minimum number of coins for an amount.

coins, amount = [1, 3, 4], 6
dp = [0] + [float("inf")] * amount
for i in range(1, amount + 1):
    dp[i] = min(dp[i - c] + 1 for c in coins if c <= i)
print(dp[amount])
