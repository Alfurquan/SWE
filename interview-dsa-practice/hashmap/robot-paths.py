from typing import List, Tuple

class RobotPaths:
    def get_paths(self, grid: List[List[str]]) -> List[List[Tuple[int, int]]]:
        if not grid:
            return []

        rows = len(grid)
        cols = len(grid[0])

        visited: List[List[bool]] = [[False for _ in range(cols)] for _ in range(rows)]
        result: List[List[Tuple[int, int]]] = []
        self.directions: List[List[int]] = [[-1, 0], [1, 0], [0, -1], [0, 1]]

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 'S':
                    path: List[Tuple[int, int]] = [(row, col)]
                    self.dfs(grid, row, col, visited, path, result)

        return result

    def dfs(self, grid: List[List[str]], row: int, col: int, visited: List[List[bool]], path: List[Tuple[int, int]], result: List[List[Tuple[int, int]]]):
        if grid[row][col] == 'D':
            result.append(path[:])
            return

        visited[row][col] = True
        rows = len(grid)
        cols = len(grid[0])

        for direction in self.dirs:
            nrow = row + direction[0]
            ncol = col + direction[1]

            if nrow < 0 or nrow >= rows or ncol < 0 or ncol >= cols or visited[nrow][ncol]:
                continue

            if grid[nrow][ncol] != '1':
                path.append((nrow, ncol))
                self.dfs(grid, nrow, ncol, visited, path, result)
                path.pop()

        visited[row][col] = False