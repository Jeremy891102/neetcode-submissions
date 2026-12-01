class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest = 10000000000
        max_profit = 0 
        for i in range(len(prices)):
            
            if lowest > prices[i]:
                lowest = prices[i]
            else:
                
                profit = prices[i] - lowest

                if profit > max_profit:
                    max_profit = profit

        return max_profit
