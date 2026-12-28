class Solution(object):
    def maxLevel(self, x, fastRate, slowRate, t):
        """
        :type x: int
        :type fastRate: int
        :type slowRate: int
        :type t: int
        :rtype: int
        """
        while t > 0 and x < 100:
            if x < 70 and t >= fastRate:
                x += 1
                t -= fastRate
            elif x >= 70 and t >= slowRate:
                x += 1
                t -= slowRate
            else:
                break

        return x
        