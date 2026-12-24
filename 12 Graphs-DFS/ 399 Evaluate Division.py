class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph={}
        for i in range(len(equations)):
            a,b=equations[i]
            value=values[i]

            if a not in graph:
                graph[a]=[]
            if b not in graph:
                graph[b]=[]
            
            graph[a].append((b,value))
            graph[b].append((a,1/value))

        def dfs(start,end,product,visited):
            if start not in graph or end not in graph:
                return -1
            if start==end:
                return product
            visited.add(start)
            for adjacent,weight in graph[start]:
                if adjacent not in visited:
                    result=dfs(adjacent,end,product*weight,visited)
                    if result!=-1:
                        return result
            return -1
        answers=[]
        for a,b in queries:
            visited=set()
            results=dfs(a,b,1,visited)
            answers.append(results)
        return answers
                    