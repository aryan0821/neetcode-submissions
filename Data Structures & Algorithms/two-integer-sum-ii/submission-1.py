class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(numbers)):
            if numbers[i] in hashmap:
                return sorted([i+1, hashmap[numbers[i]]])
            hashmap[target-numbers[i]] = i+1