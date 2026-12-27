class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        potions.sort()
        answer=[]

        for i in spells:
            left=0
            right=len(potions)-1

            while left<=right:
                mid=(right+left)//2

                if i*potions[mid]>=success:
                    right=mid-1
                else:
                    left=mid+1
            answer.append(len(potions)-left)
        return answer