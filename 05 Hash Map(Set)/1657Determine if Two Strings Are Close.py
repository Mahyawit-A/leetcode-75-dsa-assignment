class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        if set(word1)!=set(word2):
            return False
        count1={}
        count2={}
        for i in word1:
            count1[i]=count1.get(i,0)+1
        for i in word2:
            count2[i]=count2.get(i,0)+1
        if sorted(count1.values())==sorted(count2.values()):
            return True
        return False