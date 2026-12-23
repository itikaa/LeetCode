class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        mp={}
        for ch in s:
            mp[ch]=mp.get(ch,0)+1
        if len(mp)<k:
            return 0
        
        freq=[]
        ans=0
        freq=sorted(mp.values())
        remove=len(freq)-k
        for i in range(remove):
            ans+=freq[i]

        return ans


        