class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Approach 1: two pointers
        # l, r = 0, len(numbers) - 1
        # while l < r:
        #     sum_numbers = numbers[l] + numbers[r]
        #     if sum_numbers > target:
        #         r -= 1
        #     elif sum_numbers < target:
        #         l += 1
        #     else:
        #         return [l+1, r+1]
        # return []

        # approach 2: Brute Force
        for i in range(len(numbers)):
            for j in range(i+1, len(numbers)):
                if (numbers[i] + numbers[j]) == target:
                    return [i+1, j+1]
        return []