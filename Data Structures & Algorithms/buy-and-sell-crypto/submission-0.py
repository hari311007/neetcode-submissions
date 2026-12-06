class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        n=len(prices)
        for i in range(0,n):
            for j in range(i+1,n):
                if((prices[j]-prices[i])>profit):
                    profit=prices[j]-prices[i]
        return profit if(profit>0) else 0
        