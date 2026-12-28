class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0
        max_profit = 0
        cheapest = 999999
        for i in range(len(prices)):
            if (prices[i] - cheapest) > max_profit:
                max_profit = prices[i] - cheapest
            if prices[i] < cheapest:
                cheapest = prices[i]
        
        return max_profit