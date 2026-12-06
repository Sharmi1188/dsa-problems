class Solution(object):
    def thirdMax(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        largest=nums[0]
        second=None
        third =None
         
        for i in nums:
            if i ==largest or i== second or i== third :
                continue
            if i>largest:
                third = second 
                second = largest
                largest =i
            elif second is None or i>second:
                third=second
                second=i
            elif third is None or i>third:
                third =i
        if  third is None:
            return largest
        else:
            return third

