class Solution(object):
    def intersection(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        count1={}
        count2={}
        
        for i in nums1:
            if i in count1:
                count1[i]+=1
            else:
                count1[i]=1
        for i in nums2:
            if i in count2 :
                count2[i]+=1
            else: 
                count2[i]=1
        result=[]
        for i in count1:
            if i in count2:
                result.append(i)
        return result