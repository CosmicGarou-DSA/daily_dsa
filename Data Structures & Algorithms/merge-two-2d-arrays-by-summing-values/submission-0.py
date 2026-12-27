class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        n = len(nums1)
        m = len(nums2)
        out = []
        i,j=0,0
        while i < n and j < m:
            if nums1[i][0] == nums2[j][0]:
                out.append(list([nums1[i][0],nums1[i][1]+nums2[j][1]]))
                i+=1
                j+=1
            elif nums1[i][0] < nums2[j][0]:
                out.append(nums1[i])
                i+=1
            else:
                out.append(nums2[j])
                j+=1
                
        while i <n:
            out.append(nums1[i])
            i+=1
        while j < m:
            out.append(nums2[j])
            j+=1
        return out