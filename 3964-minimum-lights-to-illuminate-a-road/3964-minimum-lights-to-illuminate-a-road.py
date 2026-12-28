class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n=len(lights)
        d=[0]*(n+1)
        for i in range(n):
            if lights[i]>0:
                d[max(0,i-lights[i])]+=1
                d[min(n,i+lights[i]+1)]-=1
        dark=0
        ans=0
        cover=0
        for j in range(n):
            cover+=d[j]
            if cover:
                dark=0
            else:
                dark+=1
            ans+=(dark%3)==1
        return ans



        