class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # dict - key: the number, value: index of the number
        prevMap = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in prevMap:
                return [prevMap[diff], i]
            prevMap[n] = i

