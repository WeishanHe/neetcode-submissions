class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        for i, n in enumerate(nums):
            index = [i for i in range(len(nums))]
            index.remove(i)
            for j in index:
                res[i] *= nums[j]
        
        return res
