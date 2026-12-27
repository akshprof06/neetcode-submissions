class Solution:
    def dfs(self,grid,r,c,visited):
        ROWS,COLS = len(grid),len(grid[0])

        if (min(r,c)<0 or r == ROWS or c == COLS or grid[r][c] == 0 or (r,c) in visited):
            return 0

        visited.add((r,c))
        return (1 + self.dfs(grid,r+1,c,visited) +
                    self.dfs(grid,r-1,c,visited) +
                    self.dfs(grid,r,c+1,visited) +
                    self.dfs(grid,r,c-1,visited))

    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        ROWS,COLS = len(grid),len(grid[0])
        area = 0
        visited = set()

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if( grid[r][c] ==1 and (r,c) not in visited):
                    current_area = self.dfs(grid,r,c,visited)
                    area = max(area, current_area)
        
        return area