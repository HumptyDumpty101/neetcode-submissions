class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        n = len(prices)
        start = 0
        for i in range(1,n):
            curr_profit = prices[i] - prices[start]
            if curr_profit > 0:
                profit = max(curr_profit, profit)
            else:
                start=i
        
        return profit
        