class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)

        for s in strs:
            lis = "".join(sorted(s))
            anagrams[lis].append(s)

        return list(anagrams.values())