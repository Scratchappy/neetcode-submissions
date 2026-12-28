class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dictA = {}
        res = []

        for num in nums:
            if num in dictA:
                dictA[num] += 1
            else:
                dictA[num] = 1
        
        res = sorted(dictA, key=dictA.get, reverse=True)
        for num in range(len(res)):
            if len(res) == k:
                return res
            else:
                res.pop()

        