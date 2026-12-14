class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visit = {}
        for i in range(0,len(nums),1):
            remain = target - nums[i] 
            if remain in visit:
                return [visit[remain],i] 
            visit[nums[i]] = i
        return []
            