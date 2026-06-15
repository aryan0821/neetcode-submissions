class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        needed = {}
        for i in range(len(nums)):
            if nums[i] in set(needed.keys()):
                return [needed[nums[i]], i]
            needed[target - nums[i]] = i
