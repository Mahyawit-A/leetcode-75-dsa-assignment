class Solution:
    def maxArea(self, height: list[int]) -> int:
        left=0
        right=len(height)-1
        maxA=0
        while left<right:
            w=right-left
            wheight = min(height[left], height[right])
            area=w*wheight
            maxA=max(maxA,area)
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return maxA