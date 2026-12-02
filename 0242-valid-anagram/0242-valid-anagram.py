class Solution(object):
    def isAnagram(self, s, t):
         word1= sorted(s)
         word2 = sorted(t)
         if word1== word2:
            return True
         else:
            return False