class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        nums.sort()
        rsp = []

        for i, num in enumerate(nums):
            if num == target:
                rsp.append(i)

        return rsp
