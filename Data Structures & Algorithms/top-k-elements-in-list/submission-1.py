class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums) + 1)]
        freq = {}
        for i in nums:
            freq[i] = freq.get(i, 0) + 1
        
        for key in freq:
            buckets[freq[key]].append(key)
        

        output = []
        for num in range(len(buckets)-1, -1, -1):
            for i in buckets[num]:
                output.append(i)
                if len(output) == k:
                    return output
        