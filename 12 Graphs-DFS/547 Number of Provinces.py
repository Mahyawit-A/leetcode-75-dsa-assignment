class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n=len(isConnected)
        visited=set()
        count=0
        def dfs(city):
            if city in visited:
                return
            visited.add(city)
            for i in range(n):
                if isConnected[city][i]==1:
                    dfs(i)
        for city in range(n):
            if city not in visited:
                count+=1
                dfs(city)
        return count