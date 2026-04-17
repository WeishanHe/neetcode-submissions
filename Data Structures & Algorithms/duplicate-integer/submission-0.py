class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
         # approach 1: set
         nums_set = set(nums)

         return len(nums) != len(nums_set)