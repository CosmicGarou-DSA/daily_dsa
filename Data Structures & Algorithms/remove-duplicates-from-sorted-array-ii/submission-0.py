from collections import Counter
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        freq = Counter(nums)
        l = len(nums)
        count=0
        for v,c in freq.items():
            if c == 1:
                nums.append(v)
                count+=1
            elif c >= 2:
                for i in range(2):
                    nums.append(v)
                    count+=1
        for i in range(count):
            nums[i] = nums[i+l]
        return count