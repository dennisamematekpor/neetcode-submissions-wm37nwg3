class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        num_rows, num_cols = len(grid), len(grid[0])

        def sink_island(row, col):
            is_out_of_bounds = row < 0 or row >= num_rows or col < 0 or col >= num_cols
            if is_out_of_bounds or grid[row][col] != "1":
                return

            # Mark this land cell as visited by turning it into water
            grid[row][col] = "0"

            # Spread to the four neighbors: right, down, left, up
            sink_island(row, col + 1)
            sink_island(row + 1, col)
            sink_island(row, col - 1)
            sink_island(row - 1, col)

        island_count = 0
        for row in range(num_rows):
            for col in range(num_cols):
                if grid[row][col] == "1":
                    island_count += 1
                    sink_island(row, col)

        return island_count