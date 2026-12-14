class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cheapest_price = prices[0]
        best_profit = 0
        for price in prices:
            if price < cheapest_price:
                cheapest_price = price
            profit_today = price - cheapest_price
            if profit_today > best_profit:
                best_profit = profit_today
        return best_profit

prices = [4, 6, 2, 9, 3, 7]

        