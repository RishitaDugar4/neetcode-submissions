class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        ns = set(nums)
        if len(ns) == len(nums):
            return False
        return True
