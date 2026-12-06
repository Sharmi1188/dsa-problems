class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count={}
        for i in nums:
            if i in count:
                count[i]+=1
            else:
                count[i]=1
            result=0
        for i in count:
                if count[i]==1:
                  result=i
                    
        return result
