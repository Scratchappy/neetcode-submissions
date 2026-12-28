class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dictA = {}

        for i, n in enumerate(nums):
            need = target - n
            if need in dictA:
                return [dictA[need], i]
            dictA[n] = i
       
        

        