class Solution(object):
    def maxArea(self, height):
        left=0
        right=len(height)-1
        max_water=0
        while left<right:
            distance= right-left
            min_height= min(height[left],height[right])
            water=distance*min_height
            
            max_water= max(water,max_water)
            if height[left] < height[right]:
                left+=1
            else:
                right-=1

        return max_water