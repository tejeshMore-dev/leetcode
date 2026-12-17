class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        DIRECTIONS = [ [0, 1], [0, -1], [1, 0], [-1, 0] ]
        rotten_queue = deque([])
        fresh_oranges = 0
        ans = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    rotten_queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh_oranges += 1
        
        while rotten_queue:
            q_length = len(rotten_queue)

            for _ in range(q_length):
                r, c = rotten_queue.popleft()

                for dr, dc in DIRECTIONS:
                    nr = dr + r
                    nc = dc + c

                    if (0 <= nr < ROWS) and (0 <= nc < COLS) and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh_oranges -= 1
                        rotten_queue.append((nr, nc))

            if len(rotten_queue):
                ans += 1
        
        return ans if fresh_oranges == 0 else -1


                    

        