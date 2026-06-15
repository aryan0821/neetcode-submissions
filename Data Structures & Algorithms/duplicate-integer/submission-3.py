class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        char_set = set()
        for num in nums:
            char_set.add(num)
        if len(char_set) != len(nums):
            return True
        return False
        