class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        longest=0
        count=0
        for i in nums:
            if i == 1:
                count+=1
                #so when it encounters one its count increases but when it encounters zero coun becomes zero
            else: 
                count=0
            longest=max(longest,count)
        return longest