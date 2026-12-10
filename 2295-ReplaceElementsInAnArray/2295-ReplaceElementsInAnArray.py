class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        n, m = len(nums), len(operations)

        elements = {nums[i]: i for i in range(n)}
        for i in range(m):
            nums[elements[operations[i][0]]] = operations[i][1]
            index = elements[operations[i][0]]
            elements.pop(operations[i][0])
            elements[operations[i][1]] = index
        
        return nums
