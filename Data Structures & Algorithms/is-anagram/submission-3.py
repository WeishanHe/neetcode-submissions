class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # count the number of each character and compare
        # if len(s) != len(t):
        #     return False
        
        # countS, countT = {}, {}
        # for i in range(len(s)):
        #     countS[s[i]] = countS.get(s[i], 0) + 1
        #     countT[t[i]] = countT.get(t[i], 0) + 1
        # return countS == countT
        # order the phrases and compare
        # return sorted(s) == sorted(t)

        # approach 1: sort the strings
        # return sorted(s) == sorted(t)

        # approach 2: iteration
        # for c in s:
        #     if c in t:
        #         t.replace(c, '')
        #     else:
        #         return True
        # return False

        # approach 3: count the number of character
        if len(s) != len(t):
            return False

        countS, countT = {}, {}
        for i in range(len(s)):
            countS[s[i]] = countS.get(s[i], 0) + 1
            countT[t[i]] = countT.get(t[i], 0) + 1
        return countS == countT