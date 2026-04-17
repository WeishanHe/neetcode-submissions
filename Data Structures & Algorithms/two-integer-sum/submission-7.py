class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # construct a dictionary {value: index}
        num_dict = {}
        for i, n in enumerate(nums):
            j_num = target - n
            if j_num in num_dict:
                return [num_dict[j_num], i]
            else:
                num_dict[n] = i
        return []
        
        # Brute Force: two for loop O(n^2)
        # for i in range(len(nums)):
        #     for j in range(i+1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i, j]
        # return []