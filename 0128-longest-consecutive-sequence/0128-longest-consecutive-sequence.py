class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
    
        longest=0
        count=0
        nums_set = set(nums)
        for i in nums_set:
            if i-1 not in nums_set:
                count =1
                while i+1 in nums_set:
                    count+=1
                    i+=1
            longest=max(longest,count)
        return longest