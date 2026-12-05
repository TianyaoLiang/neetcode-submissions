class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_dict = {}

        for s in strs:
            sorted_string = ''.join(sorted(s))
            if sorted_string not in ana_dict:
                ana_dict[sorted_string] = []
            ana_dict[sorted_string].append(s)
        return list(ana_dict.values())