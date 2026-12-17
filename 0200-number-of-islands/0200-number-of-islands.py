class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        DIRECTIONS = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        ans = 0

        def mark_island(row, col):
            queue = deque([(row, col)])

            while queue:
                r, c = queue.popleft()

                for dr, dc in DIRECTIONS:
                    nr = dr + r
                    nc = dc + c

                    if (0 <= nr < ROWS) and (0 <= nc < COLS) and grid[nr][nc] == "1":
                        grid[nr][nc] = "2"
                        queue.append((nr, nc))


        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    mark_island(r, c)
                    ans += 1
        
        return ans
