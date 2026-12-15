class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        len1 = len(nums1)
        len2 = len(nums2)
        if len1 > len2:
            nums1, nums2 = nums2, nums1
            len1, len2 = len2, len1
        l, r = 0, len1
        left = (len1+len2+1) //2
        while l <= r:
            mid1 = (l+r)//2
            mid2 = left - mid1
            r1 = nums1[mid1] if mid1 < len1 else float("inf")
            r2 = nums2[mid2] if mid2 < len2 else  float("inf")
            l1 = nums1[mid1-1] if mid1-1 >= 0 else float("-inf")
            l2 = nums2[mid2-1]  if mid2-1 >=0 else float("-inf")
            if l1 <= r2 and l2 <= r1:
                if (len1+len2) % 2 == 1:
                        return float(max(l1, l2))
                else:
                    return (max(l1, l2)+ min(r1, r2))/2
            
            elif l1 > r2:
                r = mid1-1
            else:
                l = mid1+1

        return 0


        
        