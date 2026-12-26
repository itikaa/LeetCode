class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        ans=[]
        bulbs.sort()
        n=len(bulbs)
        i=0
        while i<n:
            if i==n-1:
                ans.append(bulbs[i])
                break

            elif bulbs[i]==bulbs[i+1]:
                i+=2
            else:
                ans.append(bulbs[i])
                i+=1
        return ans


        