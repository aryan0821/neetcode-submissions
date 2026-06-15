class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total_product = 1
        count = 0
        res = []
        for i in range(len(nums)):
            if nums[i] == 0:
                count += 1
                continue
            if count > 1:
                break
            total_product *= nums[i]
            
        if count > 1:
            return [0] * len(nums)
        
        for j in range(len(nums)):
            if nums[j] == 0:
                res.append(total_product)
            elif count == 1:
                res.append(0)
            else:
                res.append(int(total_product / nums[j]))

        return res