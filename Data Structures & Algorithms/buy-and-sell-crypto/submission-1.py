class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = 0
        maxP = 0
        for sell in range(1, len(prices)):
            profit = prices[sell] - prices[buy]
            if profit < 0:
                buy = sell
            if profit > 0:
                maxP = max(maxP, profit)
        return maxP