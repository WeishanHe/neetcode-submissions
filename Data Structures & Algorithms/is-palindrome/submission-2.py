class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_list = s.split()
        string_s = "".join(s_list)
        alpha_string = ""
        for string in string_s:
            if string.isalpha() or string.isdigit():
                alpha_string += string
        alpha_string = alpha_string.lower()
        reversed_alpha_string = alpha_string[::-1]
        return alpha_string == reversed_alpha_string