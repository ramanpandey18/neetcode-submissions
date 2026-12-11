class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        # dp[c] = best profit with capacity c
        dp = [0] * (capacity + 1)
        # try each item
        for i in range(len(profit)):
            # big → small: item used once
# skip item (dp[c]) vs take item (leftover best + this profit)
            for c in range(capacity, weight[i] - 1, -1):
                dp[c] = max(dp[c], dp[c - weight[i]] + profit[i])
        return dp[capacity] # best profit for full capacity
