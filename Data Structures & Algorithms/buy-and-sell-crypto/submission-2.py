class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        output=0
        buy, sell=0,1
        while sell<len(prices) and buy<sell:
            if prices[sell]-prices[buy] > output:
                output=prices[sell]-prices[buy]
            sell+=1
            if prices[sell-1]<prices[buy]: buy=sell-1
            #print("sell: ",prices[sell],"buy: ",prices[buy])
        return output