class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dictA = {}

        for s in strs:
            key = "".join(sorted(s))
            if key in dictA:
                dictA[key].append(s)
            else:
                dictA[key] = [s]
        return list(dictA.values())
        