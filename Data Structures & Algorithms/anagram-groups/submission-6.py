class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # dictionary: {sorted string : [original string]}
        sorted_dict = defaultdict(list)
        for s in strs:
            sorted_s = ''.join(sorted(s)) # sorted(s) returns sorted list of characters
            sorted_dict[sorted_s].append(s)
        output_list = list(sorted_dict.values())

        return output_list
