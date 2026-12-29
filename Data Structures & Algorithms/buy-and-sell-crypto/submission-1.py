class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        res = 0
        for j in range(len(prices)):
            profit = prices[j] - prices[i]
            if prices[j] < prices[i]:
                i = j
            res = max(res, profit)
        
        return res