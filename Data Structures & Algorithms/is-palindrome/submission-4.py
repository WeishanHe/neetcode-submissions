class Solution:
    def isPalindrome(self, s: str) -> bool:
        string_s = ""
        for string in s:
            if string.isalpha() or string.isdigit():
                string_s += string.lower()
        reversed_string_s = string_s[::-1]
        return string_s == reversed_string_s