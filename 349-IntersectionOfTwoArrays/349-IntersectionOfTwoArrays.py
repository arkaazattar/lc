class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        rsp = set()

        if len(nums1) < len(nums2):
            nums_set = set(nums1)
            for num in nums2:
                if num in nums_set:
                    rsp.add(num)
        
        else:
            nums_set = set(nums2)
            for num in nums1:
                if num in nums_set:
                    rsp.add(num)
        
        return list(rsp)
