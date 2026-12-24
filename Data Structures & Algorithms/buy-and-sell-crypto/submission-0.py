class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        top = 0
        i = 0
        while(i<len(prices)):
            j = i+1
            while(j<len(prices)):
                if(prices[j] < prices[i]):
                    break
                top = max(top, prices[j] - prices[i])
                j+=1
            i=j
        return top