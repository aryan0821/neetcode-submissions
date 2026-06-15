class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        #naive solution
        max_list = []
        for r in range(len(nums)-k+1):
            max_val = float('-inf')
            for i in range(r, r+k):
                max_val = max(max_val, nums[i])
            max_list.append(max_val)
        return max_list

"""
Test: nums = [1,2,1,0,4,2,6], k = 3
r = 0
max_val = 2
max_list = [2, 2, 4, 4, 6]
"""
    

