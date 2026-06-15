class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        """
        1) make a hashmap -> first and last idx of each char
            - O(n)
        2) Merge intervals
        3) return len(merged)
        """

        last_index = defaultdict(int)
        for i, c in enumerate(s):
            last_index[c] = i
        
        size = 0
        end = 0
        res = []
        for i, c in enumerate(s):
            size += 1
            end = max(end, last_index[c])
            if i == end:
                res.append(size)
                size = 0
        return res

        
            

