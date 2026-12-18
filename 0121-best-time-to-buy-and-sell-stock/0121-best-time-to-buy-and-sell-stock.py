class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buyprice = prices[0]
        profit = 0
        for p in prices[1:]:
            if buyprice > p:
                buyprice = p
            profit = max(profit, p-buyprice)
        return profit