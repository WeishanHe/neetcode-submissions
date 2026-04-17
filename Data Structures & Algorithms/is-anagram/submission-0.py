class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # count the number of each character and compare
        # order the phrases and compare
        return sorted(s) == sorted(t)