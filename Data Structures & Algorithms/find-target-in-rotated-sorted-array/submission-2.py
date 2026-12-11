class Solution:
    def binary_search(self, nums: List[int], target: int) -> int:
        nums = sorted(nums)
        length = len(nums)
        low = 0
        high = length - 1

        while(low <= high):
            mid = (low + high) // 2

            if nums[mid] == target:
                return mid

            elif nums[mid] > target:
                high = mid - 1

            elif nums[mid] < target:
                low = mid + 1

        return -1

    def search(self, nums, target):
        mindx = nums.index(min(nums))

        nums1 = nums[:mindx]
        nums2 = nums[mindx:]

        result1 = self.binary_search(nums1, target)
        result2 = self.binary_search(nums2, target)
        if result1 != -1:
            return result1
        elif result2 != -1:
            return len(nums1) + result2
        return -1

     