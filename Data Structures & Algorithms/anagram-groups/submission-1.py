class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dictionary = defaultdict(list)
        out = []
        for s in strs:
            word = "".join(sorted(s))
            dictionary[word].append(s)
        return list(dictionary.values())