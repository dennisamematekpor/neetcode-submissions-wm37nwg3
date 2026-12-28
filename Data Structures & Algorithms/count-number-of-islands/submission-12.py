class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        num_rows, num_cols = len(grid), len(grid[0])

        def dfs(row, col):
            out_of_bounds = row < 0 or row >= num_rows or col < 0 or col >= num_cols
            if out_of_bounds or grid[row][col] == "0":
                return 
            else:
                grid[row][col] = "0"   # Set the 1 to 0
                dfs(row, col + 1)    # dfs to the right 
                dfs(row + 1, col)    # dfs to the bottom
                dfs(row, col - 1)     # dfs to the left 
                dfs(row - 1, col)    # dfs to the top 

        num_islands = 0
        for row in range(num_rows):
            for col in range(num_cols):
                if grid[row][col] == "1":
                    num_islands += 1
                    dfs(row, col)

        return num_islands