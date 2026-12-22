class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        rsp = []
        top, bottom = 0, len(matrix)
        left, right = 0, len(matrix[0])

        while top < bottom and left < right:
            # move right
            for c in range(left, right):
                rsp.append(matrix[top][c])
            top += 1

            # move down
            for r in range(top, bottom):
                rsp.append(matrix[r][right - 1])
            right -= 1
            
            # move left
            if top < bottom:
                for c in range(right - 1, left - 1, -1):
                    rsp.append(matrix[bottom - 1][c])
                bottom -= 1

            # move up
            if left < right:
                for r in range(bottom - 1, top - 1, -1):
                    rsp.append(matrix[r][left])
                left += 1

        return rsp
