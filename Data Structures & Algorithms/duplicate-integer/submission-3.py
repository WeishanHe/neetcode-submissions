class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
         # approach 1: set
        #  nums_set = set(nums)

        #  return len(nums) != len(nums_set)

        # approach 2: iteration
        # nums_list = []
        # for n in nums:
        #     if n in nums_list:
        #         return True
        #     else:
        #         nums_list.append(n)
        # return False

        nums_set = set(nums)

        return len(nums) != len(nums_set)