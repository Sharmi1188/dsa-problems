class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
      
      
        largest=0
        for acc in accounts:
            total=0
            for i in acc:
                total+= i
            
        
                if total>largest:
                    largest=total
        return largest

