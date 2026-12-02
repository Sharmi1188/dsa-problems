class Solution(object):
    def merge(self, nums1, m, nums2, n):
        length=m+n
        for i in range (n):
            nums1[m+i]=nums2[i]
        gap= length+1 //2
        while gap>0:
            left=0
            right= left+gap
            while right<length:
                 if nums1[left]>nums1[right]:
                    nums1[left],nums1[right]=nums1[right],nums1[left]
                 left +=1
                 right +=1
            if gap == 1 :
               break
            gap = (gap+1)//2

                