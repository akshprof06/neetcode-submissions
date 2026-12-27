class Solution:
    def dfs(self,grid,r,c,visited):
        ROWS,COLS = len(grid),len(grid[0])

        if (min(r,c) < 0 or r == ROWS or c == COLS or grid[r][c] == "0" or (r,c) in visited):
            return
        
        visited.add((r,c))
        
        self.dfs(grid,r+1,c,visited)
        self.dfs(grid,r-1,c,visited)
        self.dfs(grid,r,c+1,visited)
        self.dfs(grid,r,c-1,visited)

    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        count = 0
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r,c) not in visited:
                    self.dfs(grid,r,c,visited)
                    count += 1
                    
        return count