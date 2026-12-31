from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        EMPTY = 0
        FRESH = 1
        ROTTEN = 2
        num_rows, num_cols = len(grid), len(grid[0])
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        fresh_orange_count = 0
        rotten_oranges_to_spread = deque()

        # Count fresh oranges and start the search from every rotten one at once
        for row in range(num_rows):
            for col in range(num_cols):
                if grid[row][col] == FRESH:
                    fresh_orange_count += 1
                elif grid[row][col] == ROTTEN:
                    rotten_oranges_to_spread.append((row, col))

        minutes_elapsed = 0
        while fresh_orange_count > 0 and rotten_oranges_to_spread:
            # Process one full layer, which is one minute of rotting
            oranges_in_current_minute = len(rotten_oranges_to_spread)
            for _ in range(oranges_in_current_minute):
                row, col = rotten_oranges_to_spread.popleft()

                for row_step, col_step in directions:
                    neighbor_row = row + row_step
                    neighbor_col = col + col_step

                    is_out_of_bounds = (
                        neighbor_row < 0 or neighbor_row >= num_rows
                        or neighbor_col < 0 or neighbor_col >= num_cols
                    )
                    if is_out_of_bounds or grid[neighbor_row][neighbor_col] != FRESH:
                        continue

                    grid[neighbor_row][neighbor_col] = ROTTEN
                    rotten_oranges_to_spread.append((neighbor_row, neighbor_col))
                    fresh_orange_count -= 1

            minutes_elapsed += 1

        # Any fresh orange left is unreachable from every rotten one
        return minutes_elapsed if fresh_orange_count == 0 else -1