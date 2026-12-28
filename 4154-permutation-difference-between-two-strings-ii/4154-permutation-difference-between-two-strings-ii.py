class Solution(object):
    def findPermutationDifference(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: int
        """
        mp={}
        for i in range(len(t)):
            if t[i] not in mp:
                mp[t[i]]=[]
            mp[t[i]].append(i)
        # to store the occurence of ch we have already used
        id={}
        ans=0
        for i in range(len(s)):
            ch=s[i]
            if ch not in id:
                id[ch]=0
            ans+=abs(i-mp[ch][id[ch]])
            id[ch]+=1
        return ans


        