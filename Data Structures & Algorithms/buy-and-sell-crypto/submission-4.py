class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        cheapest = prices[0]
        for i in range(1,len(prices),1):
            if (prices[i] - cheapest) > max_profit:
                max_profit = prices[i] - cheapest
            if prices[i] < cheapest:
                cheapest = prices[i]
        
        return max_profit