class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        maxprofit = 0
        min = prices[0]

        while r < len(prices):
            maxprofit = max(maxprofit, prices[r] - prices[l])
            if prices[r] < min:
                l = r
                min = prices[r]
            r += 1

        return maxprofit