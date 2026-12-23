from typing import List, Deque, Tuple, Dict
from collections import deque
import heapq

class MatrixTraversal:
    def shortest_path_length(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1

        rows = len(grid)
        cols = len(grid[0])

        if grid[0][0] == 1 or grid[rows - 1][cols - 1] == 1:
            return -1
        
        if rows == 1 and cols == 1:
            return 0

        directions: List[List[int]] = [[-1, 0], [1, 0], [0, -1], [0, 1]]
        queue: Deque[Tuple[int, int, int]] = deque()
        visited: List[List[bool]] = [[False for _ in range(cols)] for _ in range(rows)]

        queue.append((0, 0, 0))
        visited[0][0] = True

        while queue:
            row, col, dist = queue.popleft()

            if row == rows - 1 and col == cols - 1:
                return dist

            for direction in directions:
                nrow = row + direction[0]
                ncol = col + direction[1]

                if nrow < 0 or nrow >= rows or ncol < 0 or ncol >= cols or visited[nrow][ncol]:
                    continue

                if grid[nrow][ncol] == 0:
                    queue.append((nrow, ncol, dist + 1))
                    visited[nrow][ncol] = True

        return -1

    def shortest_path(self, grid: List[List[int]]) -> List[List[int]]:
        if not grid:
            return []
        
        rows = len(grid)
        cols = len(grid[0])

        if grid[0][0] == 1 or grid[rows - 1][cols - 1] == 1:
            return []
        
        if rows == 1 and cols == 1:
            return [[0, 0]]

        directions: List[List[int]] = [[-1, 0], [1, 0], [0, -1], [0, 1]]
        queue: Deque[Tuple[int, int]] = deque()
        visited: List[List[bool]] = [[False for _ in range(cols)] for _ in range(rows)]
        parent: Dict[Tuple[int, int], Tuple[int, int]] = {}
        parent[(0, 0)] = (-1, -1)

        queue.append((0, 0))
        visited[0][0] = True

        while queue:
            row, col = queue.popleft()

            if row == rows - 1 and col == cols - 1:
                return self.construct_path(parent, grid)

            for direction in directions:
                nrow = row + direction[0]
                ncol = col + direction[1]

                if nrow < 0 or nrow >= rows or ncol < 0 or ncol >= cols or visited[nrow][ncol]:
                    continue

                if grid[nrow][ncol] == 0:
                    parent[(nrow, ncol)] = (row, col)
                    queue.append((nrow, ncol))
                    visited[nrow][ncol] = True

        return []

    def construct_path(self, parent: Dict[Tuple[int, int], Tuple[int, int]], grid: List[List[int]]) -> List[List[int]]:
        result: List[List[int]] = []
        rows = len(grid)
        cols = len(grid[0])

        row = rows - 1
        col = cols - 1

        while (row, col) != (-1, -1):
            result.append([row, col])
            (row, col) = parent[(row, col)]

        result.reverse()
        return result

    def minimum_cost(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1

        rows = len(grid)
        cols =  len(grid[0])

        if grid[0][0] == -1 or grid[rows - 1][cols - 1] == -1:
            return -1

        if rows == 1 and cols == 1:
            return grid[0][0]

        min_heap: List[Tuple[int, int, int]] = []
        costs: Dict[Tuple[int, int], int] = {}
        directions: List[Tuple[int, int]] = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        heapq.heappush(min_heap, (grid[0][0], 0, 0))
        costs[(0, 0)] = grid[0][0]

        while min_heap:
            cost, row, col = heapq.heappop(min_heap)

            if cost > costs[(row, col)]:
                continue

            if row == rows - 1 and col == cols - 1:
                break

            for direction in directions:
                nrow = row + direction[0]
                ncol = col + direction[1]

                if nrow < 0 or nrow >= rows or ncol < 0 or ncol >= cols:
                    continue

                if grid[nrow][ncol] == -1:
                    continue

                if (nrow, ncol) not in costs or cost + grid[nrow][ncol] < costs[(nrow, ncol)]:
                    heapq.heappush(min_heap, (cost + grid[nrow][ncol], nrow, ncol))
                    costs[((nrow, ncol))] = cost + grid[nrow][ncol]

        return -1 if (rows - 1, cols - 1) not in costs else costs[(rows - 1, cols - 1)]