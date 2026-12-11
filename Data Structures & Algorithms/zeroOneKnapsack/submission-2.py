class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        dp = [0] * (capacity + 1)
        for i in range(len(profit)):
            for c in range(capacity, weight[i] - 1, -1):
                dp[c] = max(dp[c], dp[c - weight[i]] + profit[i])
        return dp[capacity] # best profit for full capacity

# dp[c] = best profit with capacity c
# try each item
# big → small: item used once
# skip item (dp[c]) vs take item (leftover best + this profit)