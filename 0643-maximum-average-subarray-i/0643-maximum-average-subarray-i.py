class Solution(object):
    def findMaxAverage(self, nums, k):
        window = sum(nums[:k])
        max_window = window
        for i in range(k,len(nums)):
            window+= nums[i]-nums[i-k]
            max_window= max(max_window,window)
        return float( max_window)/k
        