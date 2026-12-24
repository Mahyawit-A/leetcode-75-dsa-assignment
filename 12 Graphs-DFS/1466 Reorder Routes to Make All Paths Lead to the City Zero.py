class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        graph = [[] for _ in range(n)]
        visited=set()
        for x,y in connections:
            graph[x].append((y,1))
            graph[y].append((x,0))
        def dfs(city):
            visited.add(city)
            change=0
            for adjacent,rev in graph[city]:
                if adjacent not in visited:
                    change+=rev
                    change+=dfs(adjacent)
            return change
        return dfs(0)

