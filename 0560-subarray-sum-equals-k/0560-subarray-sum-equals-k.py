class Solution(object):
    def subarraySum(self, nums, k):
        total=0
        count=0
        seen={0:1}

        for num in nums:
            total+=num
            need = total-k
            if need in seen:
             count+=seen[need]
            seen[total]=seen.get(total,0)+1
        return count