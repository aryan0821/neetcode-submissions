import math
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        minHeap = [-num for num in nums]
        heapq.heapify(minHeap)
        cur = 0
        while k > 0:
            cur = heapq.heappop(minHeap)
            k -= 1
        return -cur