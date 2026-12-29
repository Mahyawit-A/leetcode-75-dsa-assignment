class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        row_count={}

        for row in grid:
            key=tuple(row)
            row_count[key]=row_count.get(key,0)+1
        count=0

        for j in range(len(grid)):
            column=[]

            for i in range(len(grid)):
                column.append(grid[i][j])
            key=tuple(column)
            if key in row_count:
                count+=row_count[key]
        return count