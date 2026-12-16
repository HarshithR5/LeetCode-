class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit=0
        min_profit=float("inf")
        for i in range(len(prices)):
            min_profit=min(min_profit,prices[i])
            max_profit=max(max_profit,prices[i]-min_profit)
        return max_profit