class Solution:
    def sumCounts(self, arr: List[int]) -> int:
        subsum = 0
        for i in range(len(arr)):
            for j in range(i,len(arr)):
                subarr = set(arr[i:j+1])
                subsum = subsum + (len(subarr)) ** 2
        return subsum