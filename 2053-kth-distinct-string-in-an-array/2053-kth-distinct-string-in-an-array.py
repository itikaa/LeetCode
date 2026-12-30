class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        mp={}
        for i in arr:
            mp[i]=mp.get(i,0)+1
        
        for ch in arr:
            if mp[ch]==1:
                k-=1
            if k==0:
                  return ch
        return ""
        

        