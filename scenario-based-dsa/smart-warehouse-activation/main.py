from typing import List, Deque, Tuple
from collections import deque

class SmartWarehouseActivation:
    def get_min_time(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        time = 0
        inactive_count = 0

        queue: Deque[Tuple[int, int]] = deque()
        visited: List[List[bool]] = [[False for _ in range(cols)] for _ in range(rows)]
        dirs: List[List[int]] = [[-1, 0], [1, 0], [0, -1], [0, 1]]

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    inactive_count += 1
                elif grid[row][col] == 2:
                    queue.append((row, col))
                    visited[row][col] = True

        while queue and inactive_count != 0:
            size = len(queue)
            time += 1
            for _ in range(size):
                row, col = queue.popleft()

                for dir in dirs:
                    nrow = row + dir[0]
                    ncol = col + dir[1]

                    if nrow < 0 or nrow >= rows or ncol < 0 or ncol >= cols:
                        continue

                    if grid[nrow][ncol] == 1 and not visited[nrow][ncol]:
                        inactive_count -= 1
                        queue.append((nrow, ncol))
                        visited[nrow][ncol] = True

        return -1 if inactive_count != 0 else time