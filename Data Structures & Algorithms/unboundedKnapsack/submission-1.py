class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        # dp[c] = best profit with capacity c
        dp = [0] * (capacity + 1)
        # try each item
        for i in range(len(profit)): 
            # small → big: item can be reused
    # skip item (dp[c]) vs take item (leftover best + this profit)          
            for c in range(weight[i], capacity + 1):
                dp[c] = max(dp[c], dp[c - weight[i]] + profit[i])
        return dp[capacity] # best profit for full capacity
