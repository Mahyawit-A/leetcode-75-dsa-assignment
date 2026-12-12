class Solution:
    def findMaxAverage(self,nums:list[int],k:int)-> float:
        window_sum=sum(nums[:k])
        max_sum=window_sum
        for right in range(k,len(nums)):
            window_sum+=nums[right]-nums[right-k]
            max_sum=max(max_sum,window_sum)
        return max_sum/k
solution=Solution()
print(solution.findMaxAverage([1,12,-5,-6,50,10],4))

#started the loop at 0 instead of k, which would have caused an index error when trying to access nums[right-k] for the first iteration. initalized max_sum=0 instead of window_sum, which would have caused the function to return an incorrect result if all numbers in the array were negative.
