class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mini=float('inf')
        maxi=0
        for i in range(0,len(prices)):
            if prices[i]<mini:
                mini=prices[i]
            else:
                maxi=max(maxi,prices[i]-mini)
        return maxi

            


        
