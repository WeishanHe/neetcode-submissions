class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # My first approach
        # res = [1] * len(nums)
        # for i, n in enumerate(nums):
        #     index = [i for i in range(len(nums))]
        #     index.remove(i)
        #     for j in index:
        #         res[i] *= nums[j]
        
        # return res

        # can be simplified
        n = len(nums)
        res = [1] * len(nums)
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                res[i] *= nums[j]
        return res

