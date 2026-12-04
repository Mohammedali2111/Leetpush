class Solution:
    def finalPrices(self, prices):
        res = prices[:]
        for i in range(len(prices)):
            for j in range(i + 1, len(prices)):
                if prices[j] <= prices[i]:     # equal price also counts
                    res[i] = prices[i] - prices[j]
                    break
        return res