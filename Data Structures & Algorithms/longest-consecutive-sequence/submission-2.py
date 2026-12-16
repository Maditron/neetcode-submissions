class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seq = set(nums)
        maxSeq = 0

        for i in nums:
            length = 1
            if i-1 not in seq:
                while i+1 in seq:
                    i += 1
                    length += 1
                if length > maxSeq:
                    maxSeq = length
        
        return maxSeq 