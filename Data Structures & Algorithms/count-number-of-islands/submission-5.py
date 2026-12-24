class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # Define the constraints
        num_rows, num_cols = len(grid), len(grid[0])

        def sink_islands(row, col):
            out_of_bounds = row < 0 or row >= num_rows or col < 0 or col >= num_cols # greater than or equal to because the count of the rows and cols begins from zero but still clarify
            if out_of_bounds or grid[row][col] == "0":
                return 
            else:
                grid[row][col] = "0"
                sink_islands(row, col + 1) # right 
                sink_islands(row + 1, col) # down
                sink_islands(row, col - 1) # left
                sink_islands(row - 1, col) # up

        num_islands = 0
        for row in range(num_rows):
            for col in range(num_cols):
                if grid[row][col] == "1":
                    num_islands += 1
                    sink_islands(row, col)

        return num_islands