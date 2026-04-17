class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # dictionary: {sorted string : [original string]}
        # sorted_dict = defaultdict(list)
        # for s in strs:
        #     sorted_s = ''.join(sorted(s)) # sorted(s) returns sorted list of characters
        #     sorted_dict[sorted_s].append(s)
        # output_list = list(sorted_dict.values())

        # return output_list

        # hash table
        sorted_dict = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            #  Lists are mutable and cannot be used as dictionary keys so we need to turn it into a tuple
            sorted_dict[tuple(count)].append(s)

        return list(sorted_dict.values())
