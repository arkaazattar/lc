class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        nums_string = [str(num) for num in nums]

        def compare(a, b):
            if a + b > b + a:
                return -1
            elif a + b < b + a:
                return 1
            return 0

        nums_string.sort(key=cmp_to_key(compare))
        
        if nums_string[0] == "0":
            return "0"

        return "".join(nums_string)
