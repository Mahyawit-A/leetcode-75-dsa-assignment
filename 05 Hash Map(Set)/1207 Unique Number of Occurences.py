class Solution:
    def uniqueOccurrences(self,arr:list[int])->bool:
        frequency={}
        for i in arr:
            frequency[i]=frequency.get(i,0)+1
        counts=list(frequency.values())
        count_set=set(counts)
        if len(counts)==len(count_set):
            return True
        else:
            return False