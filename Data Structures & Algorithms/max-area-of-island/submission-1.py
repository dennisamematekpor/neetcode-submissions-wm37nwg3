class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        area = 0

        def dfs(row, col):
            out_of_bounds = (
                row < 0 or row >= rows or
                col < 0 or col >= cols
            )

            if out_of_bounds or grid[row][col] == 0:
                return 0
            else:

                # Mark as visited
                grid[row][col] = 0

                return (1 + 
                        dfs(row, col + 1) +
                        dfs(row + 1, col) +
                        dfs(row, col - 1) +
                        dfs(row - 1, col))

        for row in range(rows):
            for col in range(cols):
                area = max(area, dfs(row, col))

        return area