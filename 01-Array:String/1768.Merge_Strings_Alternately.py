class Solution:
    def mergeAlternately(self,word1:str,word2:str)->str:
        result=[]
        i=0
        for i in range(max(len(word1),len(word2))):
            if i<len(word1):
                result.append(word1[i])
            if i<len(word2):
                result.append(word2[i])
            i+=1
        return"".join(result)
solution=Solution()
print(solution.mergeAlternately("abc","pqr"))