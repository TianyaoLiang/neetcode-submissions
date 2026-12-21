class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_set = {}
        for s in strs:
            sorted_str = ''.join(sorted(s))
            if sorted_str not in ana_set:
                ana_set[sorted_str] = []
            ana_set[sorted_str].append(s)
        return list(ana_set.values())