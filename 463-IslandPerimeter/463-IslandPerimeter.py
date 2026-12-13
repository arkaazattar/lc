class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        perimiter = 0
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    perimiter += 4
                    
                    for dr, dc in directions:
                        r, c = row + dr, col + dc

                        if 0 <= r < rows and 0 <= c < cols and grid[r][c] == 1:
                            perimiter -= 1
        
        return perimiter
