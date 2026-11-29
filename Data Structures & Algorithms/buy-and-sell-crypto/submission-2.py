class Solution(object):
    def maxProfit(self, prices):
        cheapest = prices[0]
        best = 0
        for price in prices:
            cheapest = min(cheapest, price)      
            best = max(best, price - cheapest)   
        return best

            


        


        