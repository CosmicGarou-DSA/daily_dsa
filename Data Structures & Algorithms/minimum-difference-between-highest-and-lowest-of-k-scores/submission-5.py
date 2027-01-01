class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        n = len(nums)
        nums = sorted(nums)
        Min = float('inf')
        l,r = 0,k-1

        if n == 1 or k == 1 :
            return 0

        while l < r and r < n:
            diff = nums[r] - nums[l]
            Min = min(Min, diff)
            r+=1
            l+=1
        
        return Min