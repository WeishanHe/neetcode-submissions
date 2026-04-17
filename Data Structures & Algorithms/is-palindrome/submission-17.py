class Solution:
    def isPalindrome(self, s: str) -> bool:

        # Approach 1
        # string_s = ""
        # for string in s:
        #     if string.isalpha() or string.isdigit():
        #         string_s += string.lower()
        # reversed_string_s = string_s[::-1]
        # return string_s == reversed_string_s

        # Approach 2: two pointers 
        l, r = 0, len(s) - 1
        while l < r:
            while (l < r) and (not self.alphaNum(s[l])):
                l += 1
            while (l < r) and (not self.alphaNum(s[r])):
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True

    def alphaNum(self, c):
        return ((ord('A') <= ord(c) <= ord('Z')) or
        (ord('a') <= ord(c) <= ord('z')) or
        (ord('0') <= ord(c) <= ord('9')))

