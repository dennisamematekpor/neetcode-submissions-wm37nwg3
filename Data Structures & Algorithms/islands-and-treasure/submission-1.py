class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        n_rows, n_cols = len(grid), len(grid[0])
        TREASURE = 0
        DEFAULT_LAND = 2147483647
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        unvisited_land = deque()
        for row in range(n_rows):
            for col in range(n_cols):
                if grid[row][col] == TREASURE:
                    unvisited_land.append((row, col))

        while unvisited_land:

            row, col = unvisited_land.popleft()
            distance_here = grid[row][col]

            for n_row, n_col in directions:
                neighbor_row = row + n_row
                neighbor_col = col + n_col

                out_of_bounds = (neighbor_row < 0 or neighbor_row >= n_rows or neighbor_col < 0 or neighbor_col >= n_cols)
                if out_of_bounds or grid[neighbor_row][neighbor_col] != DEFAULT_LAND:
                    continue

                grid[neighbor_row][neighbor_col] = distance_here + 1
                unvisited_land.append((neighbor_row, neighbor_col))
        