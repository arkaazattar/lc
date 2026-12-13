class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        seen = set()
        
        def bfs(row, col):
            q = collections.deque()
            q.append((row,col))
            seen.add((row, col))
            perimiter = 0
            while q:
                row, col = q.popleft()
                for dr, dc in directions:
                    r, c = row + dr, col + dc
                    if r in range(rows) and c in range(cols) and grid[r][c] == 1 and (r, c) not in seen:
                        q.append((r, c))
                        seen.add((r, c))
                    elif (r, c) not in seen:
                        perimiter += 1
            return perimiter                        

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    return bfs(row, col)
