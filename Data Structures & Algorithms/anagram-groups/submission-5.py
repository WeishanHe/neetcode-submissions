class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # dictionary: {sorted string : [original string]}
        sorted_dict = {}
        for s in strs:
            sorted_s = tuple(sorted(s))
            sorted_dict[sorted_s] = sorted_dict.get(sorted_s, [])
            sorted_dict[sorted_s].append(s)
        output_list = [anagrams for anagrams in sorted_dict.values()]

        return output_list
