class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # approach 1: sort the strings
        # return sorted(s) == sorted(t)

        # approach 2: collections
        # from collections import Counter
        # return Counter(s) == Counter(t)

        # approach 3: count the number of character
        # if len(s) != len(t):
        #     return False

        # countS, countT = {}, {}
        # for i in range(len(s)):
        #     countS[s[i]] = countS.get(s[i], 0) + 1
        #     countT[t[i]] = countT.get(t[i], 0) + 1
        # return countS == countT

        # approce 4: hash table (using array)
        if len(s) != len(t):
            return False

        count = [0] * 26
        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1
        
        for value in count:
            if value != 0:
                return False
        return True