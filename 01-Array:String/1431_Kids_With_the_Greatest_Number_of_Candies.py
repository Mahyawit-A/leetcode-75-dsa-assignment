class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max=0
        for i in range (len(candies)):
            if max<candies[i]:
                max=candies[i]
        result=[]
        for i in range (len(candies)):
            if candies[i]+extraCandies>=max:
                result.append(True)
            else:
                result.append(False)
        return result
