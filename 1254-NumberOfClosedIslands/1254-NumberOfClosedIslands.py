class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        rsp = 0
        rows, cols = len(grid), len(grid[0])
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        def bfs(r, c):
            q = collections.deque()
            q.append((r, c))
            closed = True

            while q:
                r, c = q.popleft()
                if r == 0 or r == rows - 1 or c == 0 or c == cols - 1:
                    closed = False
                for dr, dc in directions:
                    row, col = r + dr, c + dc
                    if row >= 0 and row < rows and col >= 0 and col < cols and grid[row][col] == 0:
                        q.append((row, col))
                        grid[row][col] = 1

            return 1 if closed else 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    rsp += bfs(r, c)

        return rsp
