class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        num_rows, num_cols = len(grid), len(grid[0])
        UNVISITED_LAND = 2147483647
        TREASURE = 0
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        cells_to_visit = deque()

        for row in range(num_rows):
            for col in range(num_cols):
                if grid[row][col] == TREASURE:
                    cells_to_visit.append((row, col))

        while cells_to_visit:
            row, col = cells_to_visit.popleft()
            distance_here = grid[row][col]

            for row_step, col_step in directions:
                neighbor_row = row + row_step 
                neighbor_col = col + col_step

                out_of_bounds = neighbor_row < 0 or neighbor_row >= num_rows or neighbor_col < 0 or neighbor_col >= num_cols
                if out_of_bounds or grid[neighbor_row][neighbor_col] != UNVISITED_LAND:
                    continue 

                grid[neighbor_row][neighbor_col] = distance_here + 1
                cells_to_visit.append((neighbor_row, neighbor_col))