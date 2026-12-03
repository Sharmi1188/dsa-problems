class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        
        result=[]
        for i in range(len(nums)):
            result.append(nums[i]*nums[i])
        return sorted(result)