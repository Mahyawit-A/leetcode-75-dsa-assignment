class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        cash=0
        hold=-prices[0]

        for price in prices[1:]:
            hold=max(hold,cash-price)
            cash=max(cash,hold+price-fee)
        return cash