class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Brute Force
        res = 0
        for i in range(len(heights)):
            for j in range(1, len(heights)):
                area = min(heights[i], heights[j]) * (j - i)
                res = max(area, res)
        return res


        