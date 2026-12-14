class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        num=[abs(i) for i in nums]
        num.sort()
        return num[-1]*num[-2]*(10**5)

        