class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seq = set(nums)
        maxSeq = 0

        for i in seq:
            if i-1 not in seq:
                length = 1
                while i+1 in seq:
                    i += 1
                    length += 1
                if length > maxSeq:
                    maxSeq = length
        
        return maxSeq 