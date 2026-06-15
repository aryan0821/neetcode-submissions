class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(len(nums)-2):
            l, r = i + 1, len(nums)-1
            target = -1 * nums[i]
            while l < r:
                if nums[l] + nums[r] == target:
                    new = [nums[i], nums[l], nums[r]]
                    if new not in res:
                        res.append(new)
                if nums[l] + nums[r] < target:
                    l += 1
                else:
                    r -= 1
        return res