class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])

        def dfs(row, col):
            out_of_bounds = row < 0 or row >= rows or col < 0 or col >= cols
            if out_of_bounds or grid[row][col] == "0":
                return 
            else:
                grid[row][col] = "0" # set it to "0"
                dfs(row, col + 1) # right
                dfs(row + 1, col) # down
                dfs(row, col - 1) # left
                dfs(row - 1, col) # up 

        num_islands = 0 
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "1":
                    num_islands += 1
                    dfs(row, col)

        return num_islands