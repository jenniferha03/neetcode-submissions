from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0]) 
        queue = deque()
        fresh_count = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh_count += 1

        if fresh_count == 0:
            return 0

        minute = 0
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while queue:
            size = len(queue)
            rotted_flag = False

            for i in range(size):
                r, c = queue.popleft()

                for drow, dcol in directions:
                    nr, nc = r + drow, c + dcol

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        queue.append((nr, nc))
                        fresh_count -= 1 
                        rotted_flag = True

            if rotted_flag and fresh_count > 0:
                minute += 1

            # if rotted_flag:
        minute += 1
            
        print(minute, fresh_count)
        if fresh_count == 0:
            return minute
        else:
            return -1
