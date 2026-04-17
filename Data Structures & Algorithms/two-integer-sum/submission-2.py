class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # construct a dictionary {value: index}
        num_dict = {}
        for i, n in enumerate(nums):
            j_num = target - n
            if j_num in num_dict:
                return sorted([i, num_dict[j_num]])
            else:
                num_dict[n] = i